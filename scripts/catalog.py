"""Source catalogue, file names and exact PDF editions used by the skill."""
import csv
import hashlib
import re
from pathlib import Path
from urllib.parse import urlparse

from openpyxl import load_workbook
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
PAPERS = ROOT / "papers"
SKILL = ROOT / ".agents" / "skills" / "neuro-model-experiment"
CONVERTER = SKILL.parent / "book-to-skill"
WORK = ROOT / "work"
TOPICS = {
    "细胞与突触机制": "ch01-cell-synapse",
    "感觉编码与感知": "ch02-sensory",
    "空间导航与记忆": "ch03-navigation-memory",
    "决策学习与运动": "ch04-decision-movement",
    "网络动力学与脑状态": "ch05-network-states",
    "其他与交叉方向": "ch06-cross-disciplinary",
}


def paper_id(value):
    return f"P{int(value):03d}"


def checksum(path):
    h = hashlib.sha256()
    with path.open("rb") as src:
        for block in iter(lambda: src.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def filename_label(value):
    cleaned = re.sub(r'[<>:"/\\|?*_()（）\x00-\x1f]', '-', value)
    return re.sub(r'\s+', ' ', cleaned).strip(' .-_')


def pdf_path(row):
    name = row["文件名"]
    if not name:
        return None
    if (Path(name).name != name or re.search(r'[<>:"/\\|?*\x00-\x1f（）()]', name)
            or name.count("_") != 2 or not name.endswith(".pdf")):
        raise ValueError(f"文件名需为 期刊_模型_实验.pdf：{name}")
    journal = row["期刊或会议"].strip()
    journal_labels = {filename_label(journal)[:64].rstrip()}
    for keyword, alias in (("CVPR", "CVPR"), ("EMBC", "IEEE EMBC"), ("NeurIPS", "NeurIPS")):
        if keyword in journal:
            journal_labels.add(alias)
    if journal.casefold() == "eneuro":
        journal_labels.add("eNeuro")
    journal_label, model_label, experiment = name[:-4].split("_")
    model = row["模型"]
    # Repeated model/experiment pairs may carry a shortened title in the model field of the filename.
    suffix = model_label.removeprefix(model + "-")
    title_variant = (model_label.startswith(model + "-") and bool(suffix)
                     and filename_label(row["论文原标题"]).startswith(suffix))
    if (journal_label not in journal_labels or experiment != row["生物实验或复用数据"]
            or (model_label != model and not title_variant)):
        raise ValueError(f"文件名与三项元数据不一致：{name}")
    return PAPERS / name


def load_catalogue():
    with (DATA / "文献下载清单.csv").open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    records = {}
    names = set()
    for row in rows:
        key = paper_id(row["总表序号"])
        path = pdf_path(row)
        name = path.name.casefold() if path is not None else ""
        if key in records or (name and name in names):
            raise ValueError(f"重复编号或文件名：{key}")
        if name:
            if not re.fullmatch(r"[0-9a-f]{64}", row["SHA256"]) or not row["PDF页数"].isdigit() or int(row["PDF页数"]) < 1:
                raise ValueError(f"缺少确切的 PDF 版本信息：{key}")
        elif any(row[k] for k in ("SHA256", "PDF页数", "PDF下载链接")) or row["随库示例"] == "是":
            raise ValueError(f"{key} 未归档，文件信息与状态不符")
        for field in ("PDF下载链接", "发表版论文链接"):
            if field == "PDF下载链接" and not row[field]:
                continue
            u = urlparse(row[field])
            if u.scheme not in ("https", "http") or not u.hostname or u.username or u.password:
                raise ValueError(f"{key} 的 {field} 需要公开文献链接")
        if row["随库示例"] not in ("是", "否") or row["研究方向"] not in TOPICS:
            raise ValueError(f"{key} 的示例标记或研究方向有误")
        if name:
            names.add(name)
        records[key] = row
    return records


def load_evidence(records):
    wb = load_workbook(DATA / "论文总表.xlsx", read_only=True, data_only=True)
    try:
        rows = iter(wb["论文总表"].values)
        header = next(rows)
        studies = {}
        for row in rows:
            val = dict(zip(header, row))
            key = paper_id(val["总表序号"])
            if key in studies or records[key]["论文原标题"] != val["题目"]:
                raise ValueError(f"工作簿与清单的题名或编号不一致：{key}")
            studies[key] = val
        if set(studies) != set(records):
            raise ValueError("论文总表与清单未一一对应")
        figs = {key: [] for key in records}
        for i, label, p in list(wb["图页定位"].values)[1:]:
            key = paper_id(i)
            if not label or not 1 <= int(p) <= int(records[key]["PDF页数"]):
                raise ValueError(f"图页定位有误：{key} {p}")
            figs[key].append((str(label), int(p)))
        for key, group in figs.items():
            level = records[key].get("核对层级", "逐图核实")
            if level not in {"逐图核实", "摘要关联明确", "摘要复核排除", "摘要神经关联待核"} or bool(group) != (level == "逐图核实"):
                raise ValueError(f"{key} 核对层级与登记图页不符")
            if studies[key].get("核对层级", level) != level:
                raise ValueError(f"{key} 总表和清单的核对层级不符")
        return studies, figs
    finally:
        wb.close()


def load_method_index(records):
    """Read paper-specific methods with a stable link to the source catalogue."""
    notes = {}
    with (DATA / "模型与实测对照索引.csv").open(encoding="utf-8-sig", newline="") as source:
        for note in csv.DictReader(source):
            key = note["编号"]
            if key in notes or key not in records or note["论文题名"] != records[key]["论文原标题"]:
                raise ValueError(f"方法索引与总表的编号或题名不一致：{key}")
            notes[key] = note
    return notes


def check_pdf(path, row):
    if checksum(path) != row["SHA256"]:
        raise ValueError(f"PDF 与收录版本不同，请核对下载版本和图页：{path.name}")
    reader = PdfReader(path, strict=False)
    try:
        if len(reader.pages) != int(row["PDF页数"]):
            raise ValueError(f"PDF 页数变化：{path.name}")
    finally:
        reader.close()
