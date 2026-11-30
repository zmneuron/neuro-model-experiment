# 网络动力学与脑状态

比较全脑模型前先写出观测过程。脉冲网络生成放电，MEG/EEG 记录传感器投影，fMRI 连接由经过血流和时间采样处理的信号计算，SEEG 受电极位置限制。相同的“连接更相似”可以出现在这些不同层次。

## 从观察量选择检验

| 数据与问题 | 合适的输出或参照 | 案例 |
|---|---|---|
| 比较 fMRI 的静态或动态连接 | 同一脑区、相同预处理、相同窗长下的连接矩阵或状态统计 | [P020](papers/p020.md)、[P045](papers/p045.md)、[P122](papers/p122.md)、[P146](papers/p146.md) |
| 由 MEG 功率谱反演参数 | 同一频率轴上的谱形、区域峰值及参数后验 | [P063](papers/p063.md)、[P111](papers/p111.md) |
| 从群体尖峰推断潜在动力学 | 留出神经元的尖峰似然、留出时段预测及运动读出 | [P096](papers/p096.md)、[P106](papers/p106.md)、[P133](papers/p133.md) |
| 预测刺激或发作传播 | 经过电极投影的波形、招募顺序、脑区定位的精确率及召回率 | [P011](papers/p011.md)、[P047](papers/p047.md)、[P065](papers/p065.md)、[P128](papers/p128.md) |
| 推断宏观状态的细胞或回路机制 | 在同一组参数下同时满足局部放电与跨区连接约束 | [P054](papers/p054.md)、[P113](papers/p113.md)、[P127](papers/p127.md) |

## 实例 · 个体癫痫模型应与哪一份“真值”比较

个体 Epileptor 模型利用结构影像、SEEG 和网络传播假设估计致痫区。在 [P065](papers/p065.md) 的53例回顾性资料中，图5分别使用术前临床定位和术后切除范围。以统一阈值 0.5 与术前定位比较时，平均精确率为 0.613、召回率为 0.478。提高某个阈值可以改变这两项指标的取舍。术后切除区还受手术方案制约，其与发作结局构成另一项比较。[P065](papers/p065.md)

应用时可把患者作为汇总单位，列出比较对象、定位阈值、可见的电极范围及结局分层。若已有自发和诱发发作，可固定一套节点与观测投影，在另一种发作条件上检验。若有不同分辨率的模型，可并列报告时间容差下的精确率和召回率。[P047](papers/p047.md)、[P011](papers/p011.md)。上述研究是回顾性模型评价，用于个体临床决策还需要相应的独立临床验证。

## 两种不同的“结构足以解释功能”

几何模态研究检验在给定模式数下能重建多少皮层活动空间结构，也以传播时滞检查波动模型。引入稀疏长程连接的研究则在自己的图表示、目标数据与误差定义下比较任务图重建。把这两项工作用于新研究时，应给不同候选模型相同的皮层表面、分区、模态数和误差度量。随后分别比较任务图、长程连接及时间延迟，才能对同一问题排序。[P036](papers/p036.md)、[P068](papers/p068.md)

在线虫，单细胞刺激产生的实测传播核与已知解剖连接可分别用于预测自发活动。先用刺激定义方向性的影响，再检验这些影响能解释多少细胞对之间的自发相关。这与上面的空间重建形成互补，额外利用了时间过程和干预。[P075](papers/p075.md)

## 相似的现象可以由哪些参数产生

慢波随年龄变化可用外部兴奋驱动下降、半球间耦合减弱或局部突触减少等模型加以解释。[P032](papers/p032.md)、[P051](papers/p051.md)、[P077](papers/p077.md) 采用的年龄资料和网络均不同，不能直接比较三个机制的优劣。设计下一次比较时，可用同一群体的慢波振幅、频率、上下状态时长和跨区同步性去约束多个机制，再选择模型预测分歧最大的读出。[P032](papers/p032.md) 的图号对应所收录的预印本。[P032](papers/p032.md)、[P051](papers/p051.md)、[P077](papers/p077.md)

临床或药物模型也应保留这个区分。患者资料中的状态差异、模型中改变受体增益后的位移，以及实际接受干预后的反应，各用各自的数据评价。[P060](papers/p060.md)、[P088](papers/p088.md)、[P104](papers/p104.md)

## 本主题收录论文

[P008](papers/p008.md) · [P011](papers/p011.md) · [P014](papers/p014.md) · [P018](papers/p018.md) · [P020](papers/p020.md) · [P025](papers/p025.md) · [P032](papers/p032.md) · [P036](papers/p036.md) · [P038](papers/p038.md) · [P045](papers/p045.md) · [P047](papers/p047.md) · [P051](papers/p051.md) · [P054](papers/p054.md) · [P059](papers/p059.md) · [P060](papers/p060.md) · [P063](papers/p063.md) · [P064](papers/p064.md) · [P065](papers/p065.md) · [P068](papers/p068.md) · [P071](papers/p071.md) · [P073](papers/p073.md) · [P074](papers/p074.md) · [P075](papers/p075.md) · [P077](papers/p077.md) · [P088](papers/p088.md) · [P096](papers/p096.md) · [P097](papers/p097.md) · [P104](papers/p104.md) · [P106](papers/p106.md) · [P108](papers/p108.md) · [P111](papers/p111.md) · [P112](papers/p112.md) · [P113](papers/p113.md) · [P122](papers/p122.md) · [P125](papers/p125.md) · [P127](papers/p127.md) · [P128](papers/p128.md) · [P132](papers/p132.md) · [P133](papers/p133.md) · [P137](papers/p137.md) · [P140](papers/p140.md) · [P146](papers/p146.md) · [P147](papers/p147.md) · [P155](papers/p155.md) · [P158](papers/p158.md) · [P160](papers/p160.md) · [P164](papers/p164.md) · [P172](papers/p172.md) · [P173](papers/p173.md) · [P180](papers/p180.md) · [P182](papers/p182.md) · [P185](papers/p185.md) · [P188](papers/p188.md) · [P205](papers/p205.md) · [P225](papers/p225.md) · [P230](papers/p230.md) · [P239](papers/p239.md) · [P304](papers/p304.md) · [P315](papers/p315.md) · [P325](papers/p325.md) · [P342](papers/p342.md) · [P345](papers/p345.md) · [P375](papers/p375.md) · [P406](papers/p406.md) · [P410](papers/p410.md) · [P424](papers/p424.md) · [P450](papers/p450.md) · [P460](papers/p460.md) · [P464](papers/p464.md) · [P470](papers/p470.md) · [P474](papers/p474.md) · [P479](papers/p479.md) · [P491](papers/p491.md) · [P494](papers/p494.md) · [P505](papers/p505.md) · [P511](papers/p511.md) · [P549](papers/p549.md) · [P550](papers/p550.md) · [P555](papers/p555.md) · [P570](papers/p570.md) · [P586](papers/p586.md) · [P594](papers/p594.md) · [P599](papers/p599.md) · [P602](papers/p602.md) · [P606](papers/p606.md) · [P617](papers/p617.md) · [P621](papers/p621.md) · [P628](papers/p628.md)

[论文索引](paper-index.md)
