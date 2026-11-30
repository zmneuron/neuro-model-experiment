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
}


def paper_id(value):
    return f"P{int(value):03d}"


def checksum(path):
    h = hashlib.sha256()
    with path.open("rb") as src:
        for block in iter(lambda: src.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def pdf_path(row):
    name = row["文件名"]
    if (Path(name).name != name or re.search(r'[<>:"/\\|?*\x00-\x1f（）()]', name)
            or name.count("_") != 2 or not name.endswith(".pdf")):
        raise ValueError(f"文件名需为 期刊_模型_实验.pdf：{name}")
    journal = row["期刊或会议"].strip()
    for keyword, alias in (("CVPR", "CVPR"), ("EMBC", "IEEE EMBC"), ("NeurIPS", "NeurIPS")):
        if keyword in journal:
            journal = alias
            break
    if journal.casefold() == "eneuro":
        journal = "eNeuro"
    if name != f"{journal}_{row['模型']}_{row['生物实验或复用数据']}.pdf":
        raise ValueError(f"文件名与三项元数据不一致：{name}")
    return PAPERS / name


def load_catalogue():
    with (DATA / "文献下载清单.csv").open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    records = {}
    names = set()
    for row in rows:
        key = paper_id(row["总表序号"])
        name = pdf_path(row).name.casefold()
        if key in records or name in names:
            raise ValueError(f"重复编号或文件名：{key}")
        if not re.fullmatch(r"[0-9a-f]{64}", row["SHA256"]) or int(row["PDF页数"]) < 1:
            raise ValueError(f"缺少确切的 PDF 版本信息：{key}")
        for field in ("PDF下载链接", "发表版论文链接"):
            u = urlparse(row[field])
            if u.scheme not in ("https", "http") or not u.hostname or u.username or u.password:
                raise ValueError(f"{key} 的 {field} 需要公开文献链接")
        if row["随库示例"] not in ("是", "否") or row["研究方向"] not in TOPICS:
            raise ValueError(f"{key} 的示例标记或研究方向有误")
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
        if any(not group for group in figs.values()):
            raise ValueError("每篇论文至少需要一项原文定位")
        return studies, figs
    finally:
        wb.close()


def check_pdf(path, row):
    if checksum(path) != row["SHA256"]:
        raise ValueError(f"PDF 与收录版本不同，请核对下载版本和图页：{path.name}")
    reader = PdfReader(path, strict=False)
    try:
        if len(reader.pages) != int(row["PDF页数"]):
            raise ValueError(f"PDF 页数变化：{path.name}")
    finally:
        reader.close()
