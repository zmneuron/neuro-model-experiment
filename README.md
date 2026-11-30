# 计算神经建模与实验对照

截至 2026 年 11 月 30 日，总表收录 709 篇计算神经建模与真实实验或行为数据相关的论文。198 篇已核对全文中的图表和页码，511 篇由摘要确认模型与实测数据的关联。在论文索引中可按研究问题和核对层级查找。

[使用研究技能](.agents/skills/neuro-model-experiment/SKILL.md) · [浏览 709 篇论文](.agents/skills/neuro-model-experiment/chapters/paper-index.md) · [查看实验设计速查表](.agents/skills/neuro-model-experiment/cheatsheet.md)

## 本次补检

本轮从 PubMed、Europe PMC、公开会议论文集和引用关系查得 1,443 条题录，新增总表研究 550 篇。筛选覆盖各脑区、物种与应用场景，复用实验、数据约束模型和检验模型预测均可纳入。另保留 113 条相关实验、方法、综述或预印本，及 542 条关联待核线索。[补检资料清单](data/补检资料清单.csv) · [检索式及公开版工作簿](data/论文总表.xlsx)

P160 是启动本轮补检的小脑—丘脑—皮层研究。图 8A–E 给出模型的运动皮层场电位频谱，F–J 给出小鼠实测结果。模型恢复条件增强感觉输入，动物实验采用小脑深核刺激。图位于期刊版 PDF 第 9 页。[P160 研究记录](.agents/skills/neuro-model-experiment/chapters/papers/p160.md) · [出版社图 8](https://ars.els-cdn.com/content/image/1-s2.0-S0893608023000564-gr8_lrg.jpg)

## 文献蒸馏流程图

![从文献筛选、PDF 版本核对和逐页提取，到原图对照、逐篇整理与研究技能发布。P090 展示实测与预测的直接比较，P014 展示实测数据如何用于校准模型。](docs/figures/literature-distillation.png)

[可编辑的 Excalidraw 源文件](docs/figures/literature-distillation.excalidraw) · [逐步操作说明](docs/蒸馏流程.md)

## 先读一篇

如果想用膜电位检验海马 CA1 可塑性模型，可先看 P090。研究将跑动轨迹、平台电位的发生时间和诱导前的膜电位送入模型，再把预测与实际测得的诱导后膜电位变化逐位置比较。图6位于所附 PDF 的第14页。图中的拟合与对新细胞或新诱导的预测是两种不同的检验。[P090 论文记录](.agents/skills/neuro-model-experiment/chapters/papers/p090.md)

| 研究方向 | 收录 | 随库示例全文 |
|---|---:|---|
| 细胞与突触机制 | 65 | [P090 · 平台电位与双向突触可塑性](.agents/skills/neuro-model-experiment/chapters/papers/p090.md) |
| 感觉编码与感知 | 114 | [P067 · 视网膜自然场景编码](.agents/skills/neuro-model-experiment/chapters/papers/p067.md) |
| 空间导航与记忆 | 44 | [P134 · 海马地图与位置解码](.agents/skills/neuro-model-experiment/chapters/papers/p134.md) |
| 决策学习与运动 | 126 | [P019 · 隐性运动适应](.agents/skills/neuro-model-experiment/chapters/papers/p019.md) |
| 网络动力学与脑状态 | 88 | [P097 · 意识状态与全脑动力学](.agents/skills/neuro-model-experiment/chapters/papers/p097.md) |

其他与交叉方向另收 272 篇，可直接浏览[跨方向索引](.agents/skills/neuro-model-experiment/chapters/ch06-cross-disciplinary.md)。七份随库全文按 CC BY 4.0 分发。本次新增的两份分别给出前额叶皮层电生理与网络模拟、线虫多区域钙成像与动力学预测的对照。[P225 前额叶模型](.agents/skills/neuro-model-experiment/chapters/papers/p225.md) · [P247 感觉神经元模型](.agents/skills/neuro-model-experiment/chapters/papers/p247.md) · [许可与署名](docs/文献许可.md)

198 篇研究共登记 310 处图页，采用所列版本的 PDF 文件页码。总表中有 584 篇提供所核版本的直接下载来源，P160 提供出版社原图及发表入口，其余 124 篇保留发表入口。

## 在 Codex 中使用

```sh
git clone https://github.com/zmneuron/neuro-model-experiment.git
cd neuro-model-experiment
```

在 Codex 中打开克隆的项目，即可使用项目级技能。例如可以直接提问。

> 用 $neuro-model-experiment 比较 CA1 模型中用于估参的膜电位记录和用于独立检验的记录，列出论文编号、图号和实际 PDF 页码。

直接阅读 Markdown 或使用现成技能无需安装下面的 Python 依赖。下载、重新提取或重建时，使用 Python 3.10 或更高版本。

## 从文献到技能

```sh
python -m pip install -r requirements.txt
python scripts/workflow.py verify
python scripts/workflow.py fetch --ids P095
python scripts/workflow.py extract --ids P090
python scripts/workflow.py build
python scripts/workflow.py verify
```

1. **筛选文献。** 工作簿记录纳入条件、检索记录、实验数据出处和研究字段。“论文总表”每行对应一篇论文，“图页定位”每行对应一个图、图注、表或补充说明。[公开版论文总表](data/论文总表.xlsx)
2. **取得全文与命名。** 上例的 P095 是随库示例之外的一篇。下载器按 `期刊_模型_生物实验.pdf` 命名，并以清单保存的 SHA-256 和页数核对文件版本。需要下载全部有直链的已核版本时运行 `python scripts/workflow.py fetch --all`。个别来源可能受访问条件或版本变动影响，命令会列出待重试的编号。[文献下载清单](data/文献下载清单.csv)
3. **提取与核图。** `extract` 使用仓库内的 book-to-skill 技术模式生成全文和提取方式记录，再生成逐页文本和图页索引，写入 `work/P090/` 下按版本区分的目录。未指定编号时处理七篇示例。图像中的曲线、标尺和符号应回到对应 PDF 核对。[全文提取工具](.agents/skills/book-to-skill/SKILL.md)
4. **蒸馏与重建。** 研究者或代理阅读原文，填写“原图读法”和“用于新研究”，再作跨论文主题归纳。`build` 根据核对层级生成逐篇图页解读或摘要记录，并更新索引。如希望已下载的论文也指向本地，运行 `python scripts/workflow.py build --local`。默认生成的公开版链接可直接在 GitHub 阅读。[蒸馏方法与新增文献步骤](docs/蒸馏流程.md)

## 来源和许可

全文提取工具基于 virgiliojr94 的 book-to-skill 2.0.1，仓库保留所用工具的源文件及 MIT 声明。示例论文按各自的许可分发。研究笔记表达了对具体文献的整理，以及面向新研究的方法建议。[上游版本](https://github.com/virgiliojr94/book-to-skill/tree/79b3fa66d249635453f8e9bc517fe033ac9d5a91) · [工具许可](.agents/skills/book-to-skill/LICENSE.md) · [文献署名](docs/文献许可.md)
