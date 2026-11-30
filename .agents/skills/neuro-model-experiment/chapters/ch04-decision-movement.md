# 决策学习与运动

选择正确率、运动轨迹及神经放电可以约束同一个任务的不同环节。先用任务中确实可知的信息定义模型的输入，再确定检验的是行为预测、潜在策略、神经表征还是干预后的变化。

## 从行为到神经变量

1. **重建试次。** 保留刺激、选择、奖励、反应时和会话边界。反转学习及两步任务还要保留转移类型，运动任务要区分目标出现、动作开始和反馈到达。[P004](papers/p004.md)、[P053](papers/p053.md)
2. **拟合行为层。** 多选项觅食看选项占比也看相邻选择的转移。有自发策略切换时，检验多状态模型对留出试次的预测和错误是否持续成串。[P001](papers/p001.md)、[P037](papers/p037.md)、[P081](papers/p081.md)
3. **对齐神经层。** 对每个试次生成学习率、先验、预测误差或隐状态概率，再与实际时间窗内的放电或活动模式比较。竞争解释包括近期动作、奖励、运动速度和反馈延迟。[P029](papers/p029.md)、[P120](papers/p120.md)、[P124](papers/p124.md)
4. **设计会产生不同结果的条件。** 在相同奖励时间改变遗漏概率或奖励身份，或在相同行为目标下改变感觉反馈何时到达。[P040](papers/p040.md)、[P066](papers/p066.md)、[P145](papers/p145.md)

## 实例 · 用一组行为区分多种学习机制

[P001](papers/p001.md) 让小鼠在六个水源之间自由选择。模型估计个体的选择更新，并使用各选项共享、随访问而变化的学习率。图3在同一动物上比较完整的转移矩阵，又在多个会话比较矩阵相似性和相对最优策略的差异。小鼠可能在某个水源停留了合适次数，却从不常见的起点转向它。只比较访问份额会漏掉这类误差。该文还测量和操纵多巴胺信号，为学习率的神经解释提供另一层检验。[P001](papers/p001.md)

若考虑“行为变化源于关于环境的信念改变”，同样的更新曲线可由新的状态推断或既有记忆表达产生。[P092](papers/p092.md) 将一组实验估出的参数带入三项先前研究。[P145](papers/p145.md) 则比较奖励必达与偶尔遗漏两种条件中，等待时间与奖励后放电的关系。选择哪个条件，取决于要区分的两种假设在何处作出方向不同的预测。[P092](papers/p092.md)、[P145](papers/p145.md)

## 运动模型的三个比较单位

| 比较单位 | 例子 | 判读要点 |
|---|---|---|
| 单次轨迹 | 反馈修正、视觉旋转及伸手适应。[P004](papers/p004.md)、[P019](papers/p019.md)、[P027](papers/p027.md) | 区分目标、动作及反馈对齐，分别观察早期、晚期成分 |
| 跨条件群体动力学 | 用 RNN 或运动学模型解释 PMd/M1 活动。[P135](papers/p135.md)、[P157](papers/p157.md) | 相同任务可产生相近动作。用相同的降维和保留协方差的对照比较轨迹 |
| 在线行为输出 | 尝试说话或手写的脑机接口。[P061](papers/p061.md)、[P094](papers/p094.md) | 说明词或字符、词表、纠错状态、速度、在线测试日及参加者范围 |

## 从拟合到可检验的回路预测

在果蝇中，模型先预测激活某类细胞时运动神经元的放电，再以活体伸喙行为评价预测。在线虫中，可控性分析先选出消融后应改变运动自由度的细胞，再定量测量姿态并使用假消融对照。两者都要求提前说明“神经输出发生什么变化，会对应哪个行为量”。[P048](papers/p048.md)、[P149](papers/p149.md)

一个可复用的汇报次序是先给留出行为表现，再给神经变量的条件效应，最后给干预后是否符合预先指定的方向。试次内相关、跨会话泛化和回路因果效应应分别报告。

## 本主题收录论文

[P001](papers/p001.md) · [P004](papers/p004.md) · [P009](papers/p009.md) · [P013](papers/p013.md) · [P015](papers/p015.md) · [P019](papers/p019.md) · [P021](papers/p021.md) · [P026](papers/p026.md) · [P027](papers/p027.md) · [P029](papers/p029.md) · [P031](papers/p031.md) · [P037](papers/p037.md) · [P040](papers/p040.md) · [P044](papers/p044.md) · [P048](papers/p048.md) · [P049](papers/p049.md) · [P053](papers/p053.md) · [P061](papers/p061.md) · [P066](papers/p066.md) · [P080](papers/p080.md) · [P081](papers/p081.md) · [P092](papers/p092.md) · [P094](papers/p094.md) · [P101](papers/p101.md) · [P105](papers/p105.md) · [P107](papers/p107.md) · [P114](papers/p114.md) · [P118](papers/p118.md) · [P120](papers/p120.md) · [P124](papers/p124.md) · [P135](papers/p135.md) · [P145](papers/p145.md) · [P148](papers/p148.md) · [P149](papers/p149.md) · [P152](papers/p152.md) · [P157](papers/p157.md) · [P162](papers/p162.md) · [P166](papers/p166.md) · [P167](papers/p167.md) · [P168](papers/p168.md) · [P169](papers/p169.md) · [P170](papers/p170.md) · [P176](papers/p176.md) · [P178](papers/p178.md) · [P179](papers/p179.md) · [P183](papers/p183.md) · [P184](papers/p184.md) · [P190](papers/p190.md) · [P194](papers/p194.md) · [P195](papers/p195.md) · [P196](papers/p196.md) · [P201](papers/p201.md) · [P202](papers/p202.md) · [P203](papers/p203.md) · [P206](papers/p206.md) · [P207](papers/p207.md) · [P209](papers/p209.md) · [P211](papers/p211.md) · [P212](papers/p212.md) · [P214](papers/p214.md) · [P215](papers/p215.md) · [P216](papers/p216.md) · [P218](papers/p218.md) · [P222](papers/p222.md) · [P237](papers/p237.md) · [P242](papers/p242.md) · [P249](papers/p249.md) · [P259](papers/p259.md) · [P268](papers/p268.md) · [P281](papers/p281.md) · [P284](papers/p284.md) · [P309](papers/p309.md) · [P311](papers/p311.md) · [P324](papers/p324.md) · [P326](papers/p326.md) · [P330](papers/p330.md) · [P350](papers/p350.md) · [P352](papers/p352.md) · [P356](papers/p356.md) · [P358](papers/p358.md) · [P366](papers/p366.md) · [P372](papers/p372.md) · [P385](papers/p385.md) · [P388](papers/p388.md) · [P416](papers/p416.md) · [P421](papers/p421.md) · [P449](papers/p449.md) · [P456](papers/p456.md) · [P462](papers/p462.md) · [P468](papers/p468.md) · [P472](papers/p472.md) · [P478](papers/p478.md) · [P497](papers/p497.md) · [P501](papers/p501.md) · [P507](papers/p507.md) · [P508](papers/p508.md) · [P509](papers/p509.md) · [P516](papers/p516.md) · [P517](papers/p517.md) · [P518](papers/p518.md) · [P519](papers/p519.md) · [P551](papers/p551.md) · [P560](papers/p560.md) · [P562](papers/p562.md) · [P568](papers/p568.md) · [P569](papers/p569.md) · [P579](papers/p579.md) · [P587](papers/p587.md) · [P591](papers/p591.md) · [P593](papers/p593.md) · [P601](papers/p601.md) · [P620](papers/p620.md) · [P630](papers/p630.md) · [P636](papers/p636.md) · [P637](papers/p637.md) · [P645](papers/p645.md) · [P656](papers/p656.md) · [P658](papers/p658.md) · [P681](papers/p681.md) · [P683](papers/p683.md) · [P684](papers/p684.md) · [P688](papers/p688.md) · [P689](papers/p689.md) · [P698](papers/p698.md) · [P703](papers/p703.md) · [P705](papers/p705.md)

[论文索引](paper-index.md)
