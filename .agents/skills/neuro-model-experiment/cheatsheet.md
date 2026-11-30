# 设计速查表

| 手头的问题 | 优先做的比较 | 可参照的研究 |
|---|---|---|
| 胞体波形已拟合，怎样检验通道解释 | 选不同位置、电位或输入协议，在同组参数下预测树突响应、阻断效应或留出放电 | [P084](chapters/papers/p084.md)、[P095](chapters/papers/p095.md)、[P138](chapters/papers/p138.md) |
| 平台电位是否解释位置场移动 | 按平台时间或位置对齐，比较诱导前后 ΔVm 的正负、位置和范围 | [P090](chapters/papers/p090.md)、[P144](chapters/papers/p144.md) |
| 新刺激下的感觉模型是否可靠 | 留出完整刺激，分细胞类别比较预测，附重复记录的可靠性参照 | [P017](chapters/papers/p017.md)、[P024](chapters/papers/p024.md)、[P072](chapters/papers/p072.md) |
| 输入完全相同的几个网络都能完成任务 | 查看训练未直接约束的神经量，如时滞、隐层调谐、遮挡期轨迹或干预效应 | [P031](chapters/papers/p031.md)、[P040](chapters/papers/p040.md)、[P052](chapters/papers/p052.md) |
| 路径积分和地标哪一个贡献更大 | 操作视觉增益、黑暗或地标位置，分别读出场位移、形变和局部运动误差 | [P035](chapters/papers/p035.md)、[P057](chapters/papers/p057.md)、[P136](chapters/papers/p136.md) |
| 学习率变化也可能来自策略切换 | 在重学、遗漏或反转条件比较候选模型，并检查跨试次转移及留出似然 | [P037](chapters/papers/p037.md)、[P092](chapters/papers/p092.md)、[P145](chapters/papers/p145.md) |
| 连接矩阵拟合相近，参数解释差异很大 | 增加独立的时间延迟、谱形或刺激传播，报告仍能解释数据的参数区间 | [P063](chapters/papers/p063.md)、[P068](chapters/papers/p068.md)、[P075](chapters/papers/p075.md) |
| 想把全脑或病例仿真用于定位 | 写明参照来源、患者数、电极覆盖、阈值、精确率、召回率及结局分层 | [P011](chapters/papers/p011.md)、[P047](chapters/papers/p047.md)、[P065](chapters/papers/p065.md) |
| 单试次没有真实连续放电率 | 用留出神经元或未来尖峰评价预测，另以 PSTH 或运动轨迹检验任务结构 | [P096](chapters/papers/p096.md)、[P133](chapters/papers/p133.md) |
| 刺激或模型消融后出现效果 | 写明变化发生在动物、受试者还是仿真中，有相应实测时比较同类读出 | [P014](chapters/papers/p014.md)、[P048](chapters/papers/p048.md)、[P103](chapters/papers/p103.md)、[P116](chapters/papers/p116.md) |

**记录模板**

研究对象与任务 → 驱动模型的输入 → 由哪些数据估计参数 → 与实测量同尺度的模型输出 → 留出单位或干预条件 → 误差指标与研究结论 → 论文编号、版本、图及 PDF 页。

**措辞可直接使用**

“模型拟合了参与估参的记录。”“固定参数后，在留出的刺激条件上预测了放电。”“模拟移除该通路改变了输出，作者另在活体操纵中检验了行为效应。”分别对应同资料拟合、泛化和干预，使用时补上具体指标与图号。
