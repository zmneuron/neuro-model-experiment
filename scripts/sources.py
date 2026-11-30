"""Look up a new DOI or inspect a candidate PDF before updating the catalogue."""
import argparse
import hashlib
from pathlib import Path
from urllib.parse import quote

import requests
from pypdf import PdfReader


def find(doi):
    doi = doi.strip().removeprefix("https://doi.org/").removeprefix("http://doi.org/").lower()
    if not doi.startswith("10.") or "/" not in doi:
        raise ValueError("请输入 DOI 或 doi.org 链接")
    print("发表页", "https://doi.org/" + doi)
    found = {}
    errors = []
    try:
        res = requests.get("https://www.ebi.ac.uk/europepmc/webservices/rest/search",
                           params={"query": f'DOI:"{doi}"', "format": "json", "resultType": "core"}, timeout=18)
        res.raise_for_status()
        for doc in res.json().get("resultList", {}).get("result", []):
            if doc.get("doi", "").lower() != doi:
                continue
            print("题目", doc.get("title"))
            for item in doc.get("fullTextUrlList", {}).get("fullTextUrl", []):
                if item.get("url"):
                    found[item["url"]] = f"Europe PMC · {item.get('availability', '')} · {item.get('documentStyle', '')}"
            if doc.get("pmcid"):
                found["https://europepmc.org/api/getPdf?pmcid=" + doc["pmcid"]] = "Europe PMC · PDF 候选"
    except requests.RequestException as exc:
        errors.append(f"Europe PMC: {exc}")
    try:
        res = requests.get("https://api.crossref.org/works/" + quote(doi, safe="/"), timeout=18)
        res.raise_for_status()
        item = res.json()["message"]
        print("Crossref 题目", next(iter(item.get("title", [])), doi))
        for link in item.get("link", []):
            if link.get("content-type") == "application/pdf":
                found[link["URL"]] = "Crossref · 出版社 PDF 候选"
    except requests.RequestException as exc:
        errors.append(f"Crossref: {exc}")
    for url, origin in found.items():
        print(origin, url)
    for error in errors:
        print(error)
    if len(errors) == 2:
        raise SystemExit(1)
    if not found:
        print("该 DOI 暂无数据库列出的全文入口，可从发表页、会议论文集或作者机构库核对。")


def inspect(path):
    binary = path.read_bytes()
    if not binary.startswith(b"%PDF-"):
        raise ValueError("文件缺少 PDF 标头")
    pdf = PdfReader(path)
    try:
        print("页数", len(pdf.pages))
        print("SHA256", hashlib.sha256(binary).hexdigest())
        print("PDF 标题", (pdf.metadata or {}).get("/Title") or "未嵌入")
        print("首页文字", " ".join((pdf.pages[0].extract_text() or "").split())[:480])
    finally:
        pdf.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--doi")
    group.add_argument("--inspect", type=Path, metavar="PDF")
    args = parser.parse_args()
    if args.doi:
        find(args.doi)
    else:
        inspect(args.inspect)
