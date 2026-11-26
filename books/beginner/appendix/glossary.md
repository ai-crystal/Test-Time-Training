# 附录　术语中英对照

### 问题与设定

| 中文 | 英文 | 一句话说明 |
| --- | --- | --- |
| 分布偏移 | distribution shift | 测试数据与训练数据不来自同一分布 |
| 协变量偏移 | covariate shift | 输入分布变，条件分布不变 |
| 标签偏移 | label shift | 类别比例变，类条件分布不变 |
| 概念偏移 | concept shift | 输入到标签的映射本身变了 |
| 独立同分布假设 | i.i.d. assumption | 训练与测试样本同分布且互相独立 |
| 域泛化 | domain generalization | 训练阶段就让模型对未知域鲁棒 |
| 领域自适应 | domain adaptation | 用目标域数据调整模型 |
| 测试时自适应 | test-time adaptation | 部署后用无标签数据调整模型 |
| 测试时训练 | test-time training | 部署后构造损失并做梯度更新 |
| 测试时计算 | test-time compute | 推理阶段多花算力，不改参数 |
| 持续学习 | continual learning | 学新任务时不忘旧任务 |
| 元学习 | meta-learning | 训练阶段模拟测试阶段的更新 |

### 方法与机制

| 中文 | 英文 | 一句话说明 |
| --- | --- | --- |
| 自监督学习 | self-supervised learning | 用数据自身构造标签 |
| 代理任务 | pretext task | 为学习表征而人为设计的任务 |
| 熵最小化 | entropy minimization | 让预测分布更尖锐 |
| 信息最大化 | information maximization | 单个样本自信且整体类别均衡 |
| 伪标签 | pseudo label | 用模型自身的高置信预测当标签 |
| 教师学生 | teacher-student | 用慢速更新的教师稳定学生 |
| 指数滑动平均 | exponential moving average | 参数的慢速累积 |
| 锐度感知最小化 | sharpness-aware minimization | 避开对扰动敏感的平坦度差的解 |
| 崩溃 | collapse | 预测塌到少数类别、性能持续下降 |
| 逐样本适应 | episodic adaptation | 每个样本单独更新，用完即弃 |
| 持续适应 | continual adaptation | 保留状态，跨样本累积 |
| 在线协议 | online protocol | 数据流式到达，逐条预测 |
| 离线协议 | offline protocol | 整批数据可用，可多遍遍历 |

### 结构与训练

| 中文 | 英文 | 一句话说明 |
| --- | --- | --- |
| 快速权重 | fast weights | 推理时被更新的那份参数 |
| 内层模型 | inner model | TTT 层里被训练的小模型 |
| 内循环 | inner loop | 在层内对快速权重的更新 |
| 外循环 | outer loop | 用任务损失训练整个模型 |
| 块更新 | chunk update | 按块而非按 token 做一次更新 |
| 线性注意力 | linear attention | 复杂度随长度线性增长的注意力 |
| 状态空间模型 | state space model | 用递归状态压缩历史的序列模型 |
| 低秩适配 | low-rank adaptation | 用两个小矩阵的乘积近似参数增量 |
| 批归一化 | batch normalization | 用批统计量归一化特征 |
| 仿射参数 | affine parameters | 归一化层的缩放与平移 |
| 重建目标 | reconstruction objective | 恢复被遮挡或加噪的输入 |
| 下一 token 预测 | next-token prediction | 语言模型的自回归目标 |
| 上下文压缩 | context compression | 把长上下文写进权重或状态 |
