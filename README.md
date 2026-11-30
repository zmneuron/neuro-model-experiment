# 计算神经建模与实验对照

本项目以 709 条文献记录为起点，学习怎样把神经科学问题转化为可检验的模型。逐篇梳理模型输出如何与实验观测对齐、哪些数据用于拟合或优化参数、哪些新条件可以检验预测，并从中学习实验设计、模型选择、机制解释与复现方法。写作上，从原文提炼两套可复用的段落框架。方法段学习怎样从实验、数据或模型切入，结果段学习怎样把同条件下的实测值和模型值放在一起，报告误差、预测表现和偏差出现的条件。

[模型与实验的对照流程](#模型怎样拟合并接受实验检验) · [方法部分写作图](#论文方法部分怎么写) · [结果部分写作图](#论文结果部分怎么写)

## 模型怎样拟合并接受实验检验

![科研流程图。将实验记录与模型读出对齐，用真实数据估参，在固定参数后检验新条件，并把结果组织为图和段落。](docs/figures/model-data-comparison-fit.png)

[编辑这张 Excalidraw 图](docs/figures/model-data-comparison-fit.excalidraw) · [研究设计与写作指南](.agents/skills/neuro-model-experiment/研究设计与写作.md) · [模型与实测逐篇对照表](data/模型与实测对照索引.csv) · [下载 Excel 工作簿](data/论文总表.xlsx)

**有自己的数据时**，先确定模型输出与哪项测量配对，再区分哪些资料用于估计参数、哪些可以检验预测。可以换一种刺激检验电位或钙响应，也可以留出整场会话比较行为预测，或用另一种实验测量同一生理参数。[P247 · 估参和更换刺激](.agents/skills/neuro-model-experiment/chapters/papers/p247.md) · [P037 · 留出会话](.agents/skills/neuro-model-experiment/chapters/papers/p037.md) · [P159 · 独立测量](.agents/skills/neuro-model-experiment/chapters/papers/p159.md)

**按问题阅读**，可以追问哪种新测量能区分两套机制、多少个细胞构成独立样本、哪里出现预测偏差，以及哪些材料足以复现实验。指南并列展示真实论文中的做法、结果图的安排和可填写的段落。每篇还可记录预设问题以外最值得借鉴的一项设计或发现。[研究设计与写作指南](.agents/skills/neuro-model-experiment/研究设计与写作.md) · [使用研究技能](.agents/skills/neuro-model-experiment/SKILL.md) · [按编号查论文](.agents/skills/neuro-model-experiment/chapters/paper-index.md)

**收录口径**　截至 2026 年 11 月 30 日，709 条原始记录中，690 条归为研究记录，14 条作为相关方法或数据资料，1 条的神经实验关联待核，4 条复核后排除。原编号保留，便于核查。202 条方法说明有正文或原图依据，507 条依据作者摘要。表中单列的正文候选页只供定位，图号与数据用途以已核栏目为准。[逐篇对照表与发表入口](data/模型与实测对照索引.csv)

## 论文方法部分怎么写

有自己的实验和模型时，可以先写生物实验怎样获得记录，再写模型怎样构建、哪些参数来自真实数据，以及如何把模拟输出转换成相同的观测量。P160 就按动物、行为和场电位记录、回路模型的次序展开。全目录还收录了以既有数据、模型假设、分析指标或研究设计起笔，以及按多项实验分别组织的方法。[P160 · 方法 2.1–2.4](https://doi.org/10.1016/j.neunet.2023.01.045)

![方法写法手绘图。实验如何获得真实数据，模型如何构建，数据怎样用于估参和检验，以及七种可辨认的写法。](docs/figures/writing-methods-experiment-model.png)

709 条记录逐项列出。690 条研究中取得 605 篇可读正文，602 篇可归到具体写法。另有 3 篇正文的写作起点待核，85 篇只取得摘要。总表和写法分类工作簿都可筛选方法写法、结果对比主类、图形和核对依据。逐篇记录附原文小节或图号，另有分类计数及写作示例。[下载逐篇分类 Excel](data/论文方法写法分类.xlsx) · [在线逐篇表](data/方法与结果写作核对.csv) · [查看七类写法与例句](.agents/skills/neuro-model-experiment/研究设计与写作.md#全部记录的方法写法分类) · [可编辑方法图](docs/figures/writing-methods-experiment-model.excalidraw)

## 论文结果部分怎么写

结果段先交代模型输出与哪项实测量对应，再说明是逐点配对、比较两组各自的变化，还是在留出资料上评价预测。690 条研究记录中，476 条可按具体的模型–实测对比方式归类，214 条目前只确认了数据用途、比较线索或有待核实。就图形而言，165 条同图对照、25 条分图对照、49 条以定量评价图为主。结果归类依据区分了原图、图注和作者摘要。新增核对的面板与 PDF 页码可在“方法与结果分类”页按编号查阅。[在 Excel 中筛选方法与结果](data/论文总表.xlsx)

P090 按同一空间位置比较实测与模型预测的膜电位变化，P160 则分别在模型和小鼠中比较各自的对照与干预。[P090 · 图6D](https://cdn.elifesciences.org/articles/73046/elife-73046-v3.pdf#page=14) · [P160 · 图8](https://ars.els-cdn.com/content/image/1-s2.0-S0893608023000564-gr8_lrg.jpg)

![结果写法手绘图。时序叠图、实测与预测散点、组别效应、跨图比膜电容与逐体素评分，并给出可替换的结果段。](docs/figures/writing-results-model-vs-data.png)

[实测对照的五种结果写法、原图与图注](.agents/skills/neuro-model-experiment/研究设计与写作.md#结果部分) · [可编辑结果图](docs/figures/writing-results-model-vs-data.excalidraw) · [逐篇查模型与实测怎样比较](data/模型与实测对照索引.csv)

## 本次补检

本轮从 PubMed、Europe PMC、公开会议论文集和引用关系查得 1,443 条题录，为总表增补 550 条记录。检索不限定脑区、物种或应用场景，复用实验、数据约束模型和检验模型预测均可纳入。另保留 113 条相关实验、方法、综述或预印本，及 542 条关联待核线索。[补检资料清单](data/补检资料清单.csv) · [检索式及公开版工作簿](data/论文总表.xlsx)

P160 是启动本轮补检的小脑—丘脑—皮层研究。图 8A–E 给出模型的运动皮层场电位频谱，F–J 给出小鼠实测结果。模型恢复条件增强感觉输入，动物实验采用小脑深核刺激。图位于期刊版 PDF 第 9 页。[P160 研究记录](.agents/skills/neuro-model-experiment/chapters/papers/p160.md) · [出版社图 8](https://ars.els-cdn.com/content/image/1-s2.0-S0893608023000564-gr8_lrg.jpg)

## 按研究对象查找

如果想用膜电位检验海马 CA1 可塑性模型，可先看 P090。研究将跑动轨迹、平台电位的发生时间和诱导前的膜电位送入模型，再把预测与实际测得的诱导后膜电位变化逐位置比较。图6位于所附 PDF 的第14页。图中的拟合与对新细胞或新诱导的预测是两种不同的检验。[P090 论文记录](.agents/skills/neuro-model-experiment/chapters/papers/p090.md)

| 原目录研究方向 | 记录数 | 随库示例全文 |
|---|---:|---|
| 细胞与突触机制 | 65 | [P090 · 平台电位与双向突触可塑性](.agents/skills/neuro-model-experiment/chapters/papers/p090.md) |
| 感觉编码与感知 | 114 | [P067 · 视网膜自然场景编码](.agents/skills/neuro-model-experiment/chapters/papers/p067.md) |
| 空间导航与记忆 | 44 | [P134 · 海马地图与位置解码](.agents/skills/neuro-model-experiment/chapters/papers/p134.md) |
| 决策学习与运动 | 126 | [P019 · 隐性运动适应](.agents/skills/neuro-model-experiment/chapters/papers/p019.md) |
| 网络动力学与脑状态 | 88 | [P097 · 意识状态与全脑动力学](.agents/skills/neuro-model-experiment/chapters/papers/p097.md) |

其他与交叉方向另有 272 条原始记录，可直接浏览[跨方向索引](.agents/skills/neuro-model-experiment/chapters/ch06-cross-disciplinary.md)。七份随库全文按 CC BY 4.0 分发。本次新增的两份分别给出前额叶皮层电生理与网络模拟、线虫多区域钙成像与动力学预测的对照。[P225 前额叶模型](.agents/skills/neuro-model-experiment/chapters/papers/p225.md) · [P247 感觉神经元模型](.agents/skills/neuro-model-experiment/chapters/papers/p247.md) · [许可与署名](docs/文献许可.md)

原目录为 198 篇研究登记了 310 处图页，采用所列版本的 PDF 文件页码。方法索引另补 4 篇的正文或出版社图号。总表中有 584 篇提供所核版本的直接下载来源，P160 提供出版社原图及发表入口，其余 124 篇保留发表入口。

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
4. **蒸馏与重建。** 研究者或代理阅读原文，填写“原图读法”和“用于新研究”，再作跨论文主题归纳。`build` 将逐篇对照表中已核的方法和检验条件写入研究记录，并更新索引。如希望已下载的论文也指向本地，运行 `python scripts/workflow.py build --local`。默认生成的公开版链接可直接在 GitHub 阅读。[蒸馏方法与新增文献步骤](docs/蒸馏流程.md)

## 来源和许可

全文提取工具基于 virgiliojr94 的 book-to-skill 2.0.1，仓库保留所用工具的源文件及 MIT 声明。示例论文按各自的许可分发。研究笔记表达了对具体文献的整理，以及面向新研究的方法建议。[上游版本](https://github.com/virgiliojr94/book-to-skill/tree/79b3fa66d249635453f8e9bc517fe033ac9d5a91) · [工具许可](.agents/skills/book-to-skill/LICENSE.md) · [文献署名](docs/文献许可.md)
