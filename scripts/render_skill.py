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
    use_local = row["随库示例"] == "是" or (local and pdf is not None and pdf.is_file())
    if use_local:
        check_pdf(pdf, row)
        url = Path(os.path.relpath(pdf, directory)).as_posix()
    else:
        url = urldefrag(row["PDF下载链接"])[0]
    copy = link("全文 PDF", url) if url else ""
    if use_local and row["PDF下载链接"]:
        copy += " · " + link("来源站 PDF", row["PDF下载链接"])
    locations = []
    for name, page in marks:
        label = f"{name} · PDF 第{page}页"
        locations.append(link(label, f"{url}#page={page}") if url else label)
    location = " · ".join(locations)
    if marks and not url and study.get("原文图表链接") and study["原文图表链接"] != row["发表版论文链接"]:
        location += " · " + link("出版社原图", study["原文图表链接"])
    article = link("发表版 DOI" if row["发表版DOI"] else "会议论文页", row["发表版论文链接"])
    if row["预印本DOI"]:
        article += " · " + link("预印本 DOI", "https://doi.org/" + row["预印本DOI"])
    theme = TOPICS[row["研究方向"]]
    if row.get("核对层级") == "摘要关联明确":
        detail = text(study["纳入理由"])
        quotation = str(study.get("原文定位或摘要短摘") or "").removeprefix("摘要　").strip()
        model = text(row["模型"])
        experiment = text(row["生物实验或复用数据"])
        parts = [f"# {key}　{row['论文原标题']}",
                 f"{row['发表年份']} · {row['期刊或会议']} · 摘要关联明确 · [所属主题](../{theme}.md)",
                 "## 模型与实验资料", f"**模型线索**　{model}。**实验线索**　{experiment}。"]
        if detail and (not quotation or detail != "摘要同一陈述联系模型与实际记录、实验观测或经验数据。"):
            parts.append(detail)
        if quotation:
            parts.append("**作者摘要节选**　" + quotation)
        parts.append("该记录核到摘要。具体对照图、数据用途及是否独立验证，需查阅全文。")
        if copy:
            parts.append(f"{row['PDF版本']}，{row['PDF页数']}页。{copy} · {article} · [论文索引](../paper-index.md)")
        else:
            parts.append(f"全文获取入口　{article} · [论文索引](../paper-index.md)")
        return "\n\n".join(parts)
    provenance = text(study["实验数据出处说明"])
    if provenance == text(study["实测数据在模型中的用途"]):
        provenance = ""
    if provenance in {"本文采集的实验数据，采集与记录方法见原文。", "本文报告核心实验的采集、任务设计与记录方法。"}:
        provenance = ""
    figure = text(study["原文结果图号及内容"])
    if row["预印本DOI"]:
        figure = figure.replace("公开作者稿", "预印本").replace("作者公开稿", "预印本")
        for suffix in ("正式刊版图号未确认。", "正式刊版主图编号未确认。"):
            figure = figure.replace(suffix, "")
    comparison = text(study["有无实测与模型对照图"]).removeprefix("有｜").replace("直接对照未确认｜仅核实模型结果图", "模型结果图，实测与模拟直接对照未确认")
    reading = "\n\n**原图读法**　" + text(study["原图读法"]) if study["原图读法"] else ""
    application = "\n\n**用于新研究**　" + text(study["用于新研究"]) if study["用于新研究"] else ""
    edition = (copy or "已核对的" + row["PDF版本"]) + f"（{row['PDF页数']}页）"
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
- **研究结果**　{text(study['主要结论'])}{reading}{application}

## 原文定位

总表标记为“{comparison}”。{figure}

{location}

{edition} · {article} · [论文索引](../paper-index.md)
"""


def build(records, studies, figures, local=False):
    chapters = SKILL / "chapters"
    papers = chapters / "papers"
    index = [
        "# 计算神经建模与实验论文索引", "",
        "编号沿用文献下载清单。按研究主题查看论文，核对层级列注明该条记录依据摘要还是全文图页。", "",
    ]
    # Theme synthesis is reviewed prose. Regenerate only the member list for each theme.
    for topic, chapter in TOPICS.items():
        group = [(k, r) for k, r in records.items() if r["研究方向"] == topic]
        index += [f"## {topic}", "", f"{len(group)}篇。参阅[主题方法与实例]({chapter}.md)。", "",
                  "| 编号 | 题名 | 模型 | 生物实验或复用数据 | 年份 | 核对层级 |", "|---|---|---|---|---|---|"]
        members = []
        for key, row in group:
            filename = key.lower() + ".md"
            ref = f"[{key}](papers/{filename})"
            members.append(ref)
            title = row["论文原标题"].replace("|", "&#124;")
            index.append(f"| {ref} | {title} | {row['模型']} | {row['生物实验或复用数据']} | {row['发表年份']} | {row.get('核对层级', '逐图核实')} |")
            put(papers / filename, paper_note(key, row, studies[key], figures[key], papers, local))
        source = chapters / (chapter + ".md")
        before, marker, _ = source.read_text(encoding="utf-8").partition("\n## 本主题收录论文")
        if not marker:
            raise ValueError(f"主题缺少成员索引标题：{chapter}")
        put(source, before.rstrip() + "\n\n## 本主题收录论文\n\n" + " · ".join(members) + "\n\n[论文索引](paper-index.md)")
        index.append("")
    put(chapters / "paper-index.md", "\n".join(index))
