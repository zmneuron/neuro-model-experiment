# 模型与实验的比较方法

| 比较办法 | 何时用，以及怎样实施 | 能回答什么 |
|---|---|---|
| 用另一种测量检验参数 | 用整细胞暂态和形态反演电容，再用同类细胞的带核膜片核对。注明两者单位、物种及皮层层次。[P159](chapters/papers/p159.md) | 第二种测量约束参数的物理意义 |
| 固定实际输入重放 | 将实跑轨迹、平台发生时刻和诱导前空间图送入模型，再比较 ΔVm 的位置依赖。[P090](chapters/papers/p090.md) | 在输入一致时检验学习规则的预测 |
| 留出刺激域 | 训练和测试按影片、声音、角度或浓度组合拆开，对各模型复用同一划分。[P024](chapters/papers/p024.md)、[P109](chapters/papers/p109.md)、[P119](chapters/papers/p119.md) | 可辨别对新组合的泛化与域内插值 |
| 成对改变一个机制 | 固定其余网络、刺激和评价函数，改变连接范围、通道或学习规则。若有真实药理或光遗传干预，再对照相应方向。[P030](chapters/papers/p030.md)、[P084](chapters/papers/p084.md)、[P150](chapters/papers/p150.md) | 模拟中的机制贡献，以及真实干预支持到哪一层 |
| 为参数叠加不同尺度的观测 | 同一参数组同时检验胞体与树突、局部放电与跨区连接，或两类传感器的空间图。[P012](chapters/papers/p012.md)、[P054](chapters/papers/p054.md)、[P137](chapters/papers/p137.md) | 排除只在某一个读出上吻合的参数解 |
| 以细胞或个体保留配对 | 在模型和实测间保持细胞、电极或患者的身份映射。汇总前先看个体误差。[P034](chapters/papers/p034.md)、[P065](chapters/papers/p065.md)、[P107](chapters/papers/p107.md) | 评估个体差异，识别群体平均掩盖的失败 |
| 比较潜状态数及历史依赖 | 用留出会话或试次评价行为似然，再检验成串错误、状态停留与策略内的选择曲线。[P015](chapters/papers/p015.md)、[P037](chapters/papers/p037.md)、[P081](chapters/papers/p081.md) | 判断是否需要随时间持续的策略状态 |
| 把代理变量接回观测 | 模拟脉冲转预测率，以钙或血流观测核匹配实验，神经源经前向模型投到具体电极或传感器。[P038](chapters/papers/p038.md)、[P126](chapters/papers/p126.md)、[P137](chapters/papers/p137.md) | 使相同条件下的两条曲线具有可比尺度 |
| 用可竞争的简化模型 | 将复杂网络与低维子空间、结构置换或较少节点模型置于相同测试数据上。[P006](chapters/papers/p006.md)、[P111](chapters/papers/p111.md)、[P128](chapters/papers/p128.md) | 估计额外维数、解剖信息或节点对观测的增益 |
| 检查独立读出 | 从单细胞刺激估计传播核，再预测自发相关。用行为拟合的记忆变量检验 fMRI 表征。[P007](chapters/papers/p007.md)、[P075](chapters/papers/p075.md)、[P154](chapters/papers/p154.md) | 判断一种数据中得到的结构能否解释另一种观测 |
| 以反例区分可观察规律和机制 | 对相同慢波表型比较驱动、连接或突触数变化。选择它们预测分歧的同步性、持续时间或扰动响应。[P032](chapters/papers/p032.md)、[P051](chapters/papers/p051.md)、[P077](chapters/papers/p077.md) | 明确现有数据允许多种机制的地方 |

**定义测量单位。** 相关系数可以比较曲线形状，幅值偏差另需绝对误差或校准曲线。群体平均 PSTH、单试次潜在率和离散尖峰具有不同变异来源。比较连续时序时保留时间关联，报告究竟留出整段、刺激、会话还是细胞。[P042](chapters/papers/p042.md)、[P096](chapters/papers/p096.md)、[P131](chapters/papers/p131.md)

**解释对照。** 打乱解剖连接可检验有序拓扑的贡献，与健康个体连接的比较则涉及个体特异性。两类对照的结论应分别写，并给出原文使用的评价量。[P111](chapters/papers/p111.md)、[P147](chapters/papers/p147.md)
