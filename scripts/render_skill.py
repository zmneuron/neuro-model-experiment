"""Render reviewed evidence into the public skill, with edition-specific links."""
import os
from pathlib import Path
from urllib.parse import urldefrag

from catalog import SKILL, TOPICS, check_pdf, pdf_path


def text(value):
    return str(value or "").strip().replace("\u200b", "").replace("\ufeff", "").replace("\xad", "").replace("；", "。").replace("; ", "。")


def link(label, url):
    return f"[{label}](<{url}>)"


def put(path, value):
    data = (value.strip() + "\n").encode("utf-8")
    if not path.is_file() or path.read_bytes() != data:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)


def paper_note(key, row, study, marks, directory, local):
    pdf = pdf_path(row)
    use_local = row["随库示例"] == "是" or (local and pdf.is_file())
    if use_local:
        check_pdf(pdf, row)
        url = Path(os.path.relpath(pdf, directory)).as_posix()
    else:
        url = urldefrag(row["PDF下载链接"])[0]
    copy = link("全文 PDF", url)
    if use_local:
        copy += " · " + link("来源站 PDF", row["PDF下载链接"])
    location = " · ".join(link(f"{name} · PDF 第{page}页", f"{url}#page={page}") for name, page in marks)
    article = link("发表版 DOI" if row["发表版DOI"] else "会议论文页", row["发表版论文链接"])
    if row["预印本DOI"]:
        article += " · " + link("预印本 DOI", "https://doi.org/" + row["预印本DOI"])
    provenance = text(study["实验数据出处说明"])
    if provenance in {"本文采集的实验数据，采集与记录方法见原文。", "本文报告核心实验的采集、任务设计与记录方法。"}:
        provenance = ""
    figure = text(study["原文结果图号及内容"])
    if row["预印本DOI"]:
        figure = figure.replace("公开作者稿", "预印本").replace("作者公开稿", "预印本")
        for suffix in ("正式刊版图号未确认。", "正式刊版主图编号未确认。"):
            figure = figure.replace(suffix, "")
    comparison = text(study["有无实测与模型对照图"]).removeprefix("有｜").replace("直接对照未确认｜仅核实模型结果图", "模型结果图，实测与模拟直接对照未确认")
    theme = TOPICS[row["研究方向"]]
    return f"""# {key}　{row['模型']}

{row['论文原标题']}

{row['发表年份']} · {row['期刊或会议']} · {row['PDF版本']} · [所属主题](../{theme}.md)

## 实验与模型

- **研究对象**　{text(study['研究对象'])}
- **实验或数据**　{text(study['实验方法'])}
- **数据来源**　{row['数据来源']}。{provenance}
- **模型构建**　{text(study['建模方法'])}
- **实测资料的用途**　{text(study['实测数据在模型中的用途'])}

## 模型如何接受检验

- **模型输出**　{text(study['与实测量对应的模型输出'])}
- **比较办法**　{text(study['实测与模型如何比较'])}
- **研究结果**　{text(study['主要结论'])}

**原图读法**　{text(study['原图读法'])}

**用于新研究**　{text(study['用于新研究'])}

## 原文定位

总表标记为“{comparison}”。{figure}

{location}

{copy}（{row['PDF页数']}页） · {article} · [论文索引](../paper-index.md)
"""


def build(records, studies, figures, local=False):
    chapters = SKILL / "chapters"
    papers = chapters / "papers"
    index = [
        "# 计算神经建模与实验论文索引", "",
        "编号沿用下载清单。按主题查阅模型和生物实验，打开编号可查看原题、数据用途、比较办法与对应版本的图页。", "",
    ]
    # Theme synthesis is reviewed prose. Regenerate only the member list for each theme.
    for topic, chapter in TOPICS.items():
        group = [(k, r) for k, r in records.items() if r["研究方向"] == topic]
        index += [f"## {topic}", "", f"{len(group)}篇。参阅[主题方法与实例]({chapter}.md)。", "",
                  "| 论文 | 模型 | 生物实验或复用数据 | 年份 |", "|---|---|---|---|"]
        members = []
        for key, row in group:
            filename = key.lower() + ".md"
            ref = f"[{key}](papers/{filename})"
            members.append(ref)
            index.append(f"| {ref} | {row['模型']} | {row['生物实验或复用数据']} | {row['发表年份']} |")
            put(papers / filename, paper_note(key, row, studies[key], figures[key], papers, local))
        source = chapters / (chapter + ".md")
        before, marker, _ = source.read_text(encoding="utf-8").partition("\n## 本主题收录论文")
        if not marker:
            raise ValueError(f"主题缺少成员索引标题：{chapter}")
        put(source, before.rstrip() + "\n\n## 本主题收录论文\n\n" + " · ".join(members) + "\n\n[论文索引](paper-index.md)")
        index.append("")
    put(chapters / "paper-index.md", "\n".join(index))
