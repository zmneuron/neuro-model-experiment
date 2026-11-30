# 感觉编码与感知

给定相同刺激，一个模型可以预测神经元放电，另一个可以从脑活动重建刺激。前者回答刺激如何编码，后者的得分同时受神经信号、读出和刺激先验影响。先确定预测方向，再选测试集和误差指标。

## 一段刺激如何成为检验

| 观测结构 | 如何比较 | 对应实例 |
|---|---|---|
| 有重复呈现的声音或影片 | 同一测试片段、相同时间分箱下比较放电时间过程，以重复记录估计可靠性 | 听觉编码 [P006](papers/p006.md)、[P042](papers/p042.md)，视网膜编码 [P072](papers/p072.md) |
| 不同刺激域 | 在训练域内和跨域分别测试，复用同一组细胞和评价量 | 白噪声与自然影片 [P024](papers/p024.md)、[P067](papers/p067.md) |
| 有成对细胞或中间层记录 | 同时评价单细胞预测、细胞间相关或隐单元与中间神经元的关系 | 视网膜子单元 [P056](papers/p056.md)，隐层对照 [P072](papers/p072.md) |
| 神经活动用于重建图像或语言 | 与实际留出刺激逐项对照，分别计算布局、语义或逐词评价 | 人类视觉 [P069](papers/p069.md)，连续语言 [P076](papers/p076.md) |

## 听皮层实例 · 是否需要完整的卷积网络

[P006](papers/p006.md) 以自然声音和雪貂听皮层记录建立群体卷积网络，再从动态时频感受野提取每个单元的低维子空间。图1把模型简化过程落实到了同一单元的预测放电曲线，图2按单元比较预测相关。正文报告子空间与完整网络的中位相关分别为 0.585 和 0.600。两者接近表明部分预测结构可被少数特征保留，统计差异和效应大小仍应分别说明。该比较针对文中的声音、细胞和测试条件。[P006](papers/p006.md)

据此设计比较时，先在训练数据确定保留维数，在相同测试片段重放两个模型，并查看简化失败的细胞或声音。若假设涉及时间积累，还可在相同显式声音历史下比较是否加入衰减状态。若假设涉及同一规律对新声音的适用性，应把声学调制、速率或自然性作为单独的测试条件。[P039](papers/p039.md)、[P093](papers/p093.md)、[P117](papers/p117.md)

## 单成分拟合怎样变成混合物预测

在嗅觉受体研究中，单一气味的浓度–响应关系可用来拟合竞争结合参数。保持参数固定后，研究者预测不同配方的受体响应，用独立实测的混合物响应检验。图1的二元、三元检验涉及多种受体。图2的十二组分展示针对小鼠 Olfr168。受体数和混合物复杂度须随结果同时报告。[P119](papers/p119.md)

同样的思路可用于触觉。用若干边缘角度拟合单纤维，再在留出角度对齐脉冲并测误差。留出的是刺激方向，所得结论针对新方向的泛化。双频振动、自然影片或新动物是不同的泛化轴，需要分别建测试集。[P109](papers/p109.md)、[P151](papers/p151.md)、[P033](papers/p033.md)

## 从功能预测走到回路解释

将功能模型与电镜连接对应时，先验证数字模型和体内记录在**同一细胞**上的感受野定位，再比较细胞间的连接概率。空间距离和神经突邻近本身就能提高成突触机会，需与功能相似性一同建模。[P034](papers/p034.md) 的扩展数据图4分列感受野中心的方位、仰角，适合作配准和功能一致性检查。[P034](papers/p034.md)

连接已知也允许建立多个性能相近的网络。可在模型集合中找稳定的闪光偏好或运动选择性预测，再依据具体细胞型做生理检验。模型中删除连接得到的是该实现的反事实。[P052](papers/p052.md)、[P116](papers/p116.md)

## 本主题收录论文

[P005](papers/p005.md) · [P006](papers/p006.md) · [P010](papers/p010.md) · [P016](papers/p016.md) · [P017](papers/p017.md) · [P024](papers/p024.md) · [P030](papers/p030.md) · [P033](papers/p033.md) · [P034](papers/p034.md) · [P039](papers/p039.md) · [P042](papers/p042.md) · [P043](papers/p043.md) · [P052](papers/p052.md) · [P055](papers/p055.md) · [P056](papers/p056.md) · [P062](papers/p062.md) · [P067](papers/p067.md) · [P069](papers/p069.md) · [P072](papers/p072.md) · [P076](papers/p076.md) · [P079](papers/p079.md) · [P082](papers/p082.md) · [P089](papers/p089.md) · [P093](papers/p093.md) · [P100](papers/p100.md) · [P102](papers/p102.md) · [P109](papers/p109.md) · [P116](papers/p116.md) · [P117](papers/p117.md) · [P119](papers/p119.md) · [P126](papers/p126.md) · [P141](papers/p141.md) · [P151](papers/p151.md) · [P153](papers/p153.md) · [P156](papers/p156.md) · [P161](papers/p161.md) · [P174](papers/p174.md) · [P187](papers/p187.md) · [P221](papers/p221.md) · [P223](papers/p223.md) · [P226](papers/p226.md) · [P227](papers/p227.md) · [P234](papers/p234.md) · [P240](papers/p240.md) · [P244](papers/p244.md) · [P245](papers/p245.md) · [P247](papers/p247.md) · [P273](papers/p273.md) · [P278](papers/p278.md) · [P280](papers/p280.md) · [P287](papers/p287.md) · [P288](papers/p288.md) · [P290](papers/p290.md) · [P296](papers/p296.md) · [P316](papers/p316.md) · [P322](papers/p322.md) · [P343](papers/p343.md) · [P347](papers/p347.md) · [P354](papers/p354.md) · [P370](papers/p370.md) · [P373](papers/p373.md) · [P378](papers/p378.md) · [P379](papers/p379.md) · [P380](papers/p380.md) · [P382](papers/p382.md) · [P391](papers/p391.md) · [P398](papers/p398.md) · [P399](papers/p399.md) · [P400](papers/p400.md) · [P403](papers/p403.md) · [P412](papers/p412.md) · [P422](papers/p422.md) · [P429](papers/p429.md) · [P442](papers/p442.md) · [P446](papers/p446.md) · [P455](papers/p455.md) · [P480](papers/p480.md) · [P483](papers/p483.md) · [P486](papers/p486.md) · [P489](papers/p489.md) · [P503](papers/p503.md) · [P506](papers/p506.md) · [P513](papers/p513.md) · [P520](papers/p520.md) · [P523](papers/p523.md) · [P527](papers/p527.md) · [P530](papers/p530.md) · [P534](papers/p534.md) · [P538](papers/p538.md) · [P539](papers/p539.md) · [P545](papers/p545.md) · [P546](papers/p546.md) · [P556](papers/p556.md) · [P557](papers/p557.md) · [P564](papers/p564.md) · [P565](papers/p565.md) · [P580](papers/p580.md) · [P585](papers/p585.md) · [P588](papers/p588.md) · [P597](papers/p597.md) · [P600](papers/p600.md) · [P612](papers/p612.md) · [P624](papers/p624.md) · [P625](papers/p625.md) · [P631](papers/p631.md) · [P638](papers/p638.md) · [P666](papers/p666.md) · [P677](papers/p677.md) · [P686](papers/p686.md) · [P690](papers/p690.md) · [P692](papers/p692.md) · [P701](papers/p701.md) · [P702](papers/p702.md) · [P704](papers/p704.md)

[论文索引](paper-index.md)
