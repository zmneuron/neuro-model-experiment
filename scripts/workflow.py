"""Download, extract, rebuild and check the neuroscience literature skill."""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from urllib.parse import urldefrag

import requests
from pypdf import PdfReader
from pypdf.errors import PyPdfError

from catalog import CONVERTER, PAPERS, ROOT, SKILL, WORK, check_pdf, load_catalogue, load_evidence, load_method_index, pdf_path, verify_writing_tables
from render_skill import build


def selection(parser):
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--ids", help="逗号分隔，例如 P019,P090")
    group.add_argument("--all", action="store_true", help="选择清单的全部条目")


def selected(args, records):
    if args.all:
        return list(records)
    if args.ids:
        keys = []
        for item in args.ids.split(","):
            match = re.fullmatch(r"[Pp]?(\d+)", item.strip())
            key = f"P{int(match[1]):03d}" if match else ""
            if key not in records:
                raise ValueError(f"清单中没有编号 {item}")
            if key not in keys:
                keys.append(key)
        return keys
    return [k for k, r in records.items() if r["随库示例"] == "是"]


def fetch(row):
    target = pdf_path(row)
    if target is not None and target.exists():
        check_pdf(target, row)
        return "已有此版本"
    if not row["PDF下载链接"]:
        raise ValueError("尚无所收版本的公开 PDF 直链，可查发表页 " + row["发表版论文链接"])
    PAPERS.mkdir(exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=PAPERS, suffix=".part", delete=False) as out:
        temp = Path(out.name)
    try:
        with requests.get(row["PDF下载链接"], stream=True, timeout=(12, 60),
                          headers={"User-Agent": "neuro-model-experiment/1.0 (scholarly PDF retrieval)"}) as response:
            response.raise_for_status()
            with temp.open("wb") as handle:
                for block in response.iter_content(128 * 1024):
                    handle.write(block)
        with temp.open("rb") as handle:
            if handle.read(5) != b"%PDF-":
                raise ValueError("来源返回网页；可从清单的发表链接查找同一版本 PDF")
        check_pdf(temp, row)
        try:
            os.link(temp, target)
        except FileExistsError:
            check_pdf(target, row)
        return "已下载并核对"
    finally:
        temp.unlink(missing_ok=True)


def extract(key, row, marks, mode):
    source = pdf_path(row)
    if source is None:
        raise ValueError("尚未取得已核验版本的 PDF，可查发表页 " + row["发表版论文链接"])
    check_pdf(source, row)
    output = WORK / key / (row["SHA256"][:12] + "-" + mode)
    output.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, BOOK_SKILL_WORKDIR=str(output), PYTHONDONTWRITEBYTECODE="1")
    subprocess.run([sys.executable, "-B", "-X", "utf8", str(CONVERTER / "scripts" / "extract.py"),
                    str(source), "--mode", mode, "--install-missing", "no"], env=env, check=True)
    meta = json.loads((output / "metadata.json").read_text(encoding="utf-8"))
    one = meta["sources"]
    if len(one) != 1 or one[0]["sha256"] != row["SHA256"] or not (output / "full_text.txt").stat().st_size:
        raise ValueError(f"{key} 的全文提取未通过版本核对")
    reader = PdfReader(source, strict=False)
    try:
        with (output / "pages.jsonl").open("w", encoding="utf-8") as dest:
            for p, page in enumerate(reader.pages, 1):
                dest.write(json.dumps({"page": p, "text": page.extract_text() or ""}, ensure_ascii=False) + "\n")
    finally:
        reader.close()
    evidence = {"id": key, "title": row["论文原标题"], "edition": row["PDF版本"], "sha256": row["SHA256"],
                "extraction_method": one[0]["extraction_method"], "figure_locations": marks}
    (output / "evidence.json").write_text(json.dumps(evidence, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{key} {output.relative_to(ROOT)}", flush=True)


LINKS = re.compile(r"\[([^\]\n]+)\]\((?:<([^>\n]+)>|([^()<>\n]+))\)")


def verify(records, figures, required):
    verify_writing_tables(records)
    pdf_count = 0
    for key, row in records.items():
        path = pdf_path(row)
        if path is None:
            if key in required:
                raise ValueError(f"{key} 尚无已归档版本。{row['发表版论文链接']}")
            continue
        if path.is_file():
            check_pdf(path, row)
            pdf_count += 1
        elif row["随库示例"] == "是" or key in required:
            if row["PDF下载链接"]:
                raise ValueError(f"缺少 {key}，可用 fetch --ids {key} 下载")
            raise ValueError(f"缺少 {key}，可从发表页取得所列版本并放入 papers/。{row['发表版论文链接']}")
    methods = load_method_index(records)
    cards = {p.stem.upper(): p for p in (SKILL / "chapters/papers").glob("*.md")}
    if cards.keys() != records.keys():
        raise ValueError("论文记录集合与清单不一致")
    index = (SKILL / "chapters/paper-index.md").read_text(encoding="utf-8")
    index_ids = re.findall(r"\[(P\d+)\]\(papers/p\d+\.md\)", index)
    if sorted(index_ids) != sorted(records):
        raise ValueError("技能的论文索引不完整")
    for key, card in cards.items():
        row = records[key]
        content = card.read_text(encoding="utf-8")
        if row["论文原标题"] not in content or row["发表版论文链接"] not in content:
            raise ValueError(f"{key} 题名或发表链接不一致")
        method = methods.get(key)
        if method and (not figures[key] or method["本轮方法依据"] == "本轮核读正文与图"):
            if method["模型与实测的逐篇读法"] not in content:
                raise ValueError(f"{key} 的逐篇读法与方法索引不符")
        actual = []
        for label, angle, plain in LINKS.findall(content):
            base, fragment = urldefrag(angle or plain)
            if not fragment.startswith("page="):
                continue
            pg = int(fragment[5:])
            marker = f" · PDF 第{pg}页"
            if not label.endswith(marker):
                raise ValueError(f"{key} 图页与链接不一致：{label}")
            actual.append((label[:-len(marker)], pg))
            if base.startswith(("https://", "http://")):
                if base != urldefrag(row["PDF下载链接"])[0]:
                    raise ValueError(f"{key} 图页链接指向其他版本")
            elif (card.parent / base).resolve() != pdf_path(row).resolve():
                raise ValueError(f"{key} 图页链接指向其他文件")
        if not row["PDF下载链接"] and not actual and figures[key]:
            plain = re.findall(r"(?:^| · )([^\n·]+?) · PDF 第(\d+)页(?= · |$)", content, re.M)
            actual = [(label.strip(), int(page)) for label, page in plain]
        if actual != figures[key]:
            raise ValueError(f"{key} 的图页与工作簿不一致")
    documents = list(SKILL.rglob("*.md")) + list((ROOT / "docs").glob("*.md")) + [ROOT / "README.md"]
    for path in documents:
        for _, angle, plain in LINKS.findall(path.read_text(encoding="utf-8")):
            target, _ = urldefrag(angle or plain)
            if not target or target.startswith(("https://", "http://")):
                continue
            local = (path.parent / target).resolve()
            if not local.is_relative_to(ROOT) or not local.exists():
                raise ValueError(f"{path.name} 的本地链接失效：{target}")
    print(f"核对通过：{len(records)} 条文献记录，{sum(map(len, figures.values()))}处图页，本地{pdf_count}份确切版本的 PDF。")


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    sub = cli.add_subparsers(dest="action", required=True)
    selection(sub.add_parser("fetch", help="下载清单中已核对版本的 PDF"))
    ext = sub.add_parser("extract", help="提取全文和逐页文本，生成图页清单")
    selection(ext)
    ext.add_argument("--mode", choices=["technical", "text"], default="technical")
    gen = sub.add_parser("build", help="用经核对的工作簿内容重建逐篇记录和索引")
    gen.add_argument("--local", action="store_true", help="也将已下载的其他论文指向本地")
    check = sub.add_parser("verify", help="核对技能索引、文件版本和所有图页链接")
    selection(check)
    args = cli.parse_args()
    records = load_catalogue()
    studies, figures = load_evidence(records)
    if args.action == "build":
        build(records, studies, figures, args.local)
        print(f"已生成{len(records)}份论文记录及主题索引")
        return
    keys = selected(args, records)
    if args.all:
        if args.action == "fetch":
            selected_keys = [k for k in keys if records[k]["PDF下载链接"] or
                             (records[k]["文件名"] and pdf_path(records[k]).is_file())]
        else:
            selected_keys = [k for k in keys if records[k]["文件名"]]
        if len(selected_keys) != len(keys):
            print(f"{len(keys) - len(selected_keys)} 篇尚无本操作可用的 PDF 版本或直链，发表入口见文献下载清单。")
        keys = selected_keys
    if args.action == "verify":
        verify(records, figures, set(keys))
        return
    failures = []
    for key in keys:
        try:
            if args.action == "fetch":
                print(key, fetch(records[key]), flush=True)
            else:
                extract(key, records[key], figures[key], args.mode)
        except (OSError, ValueError, RuntimeError, PyPdfError, requests.RequestException, subprocess.CalledProcessError) as exc:
            failures.append(key)
            print(f"{key}: {exc}", file=sys.stderr)
    if failures:
        raise SystemExit("未完成的编号：" + ", ".join(failures))


if __name__ == "__main__":
    main()
