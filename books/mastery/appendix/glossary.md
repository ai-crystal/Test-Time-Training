# 附录　符号与术语

## 符号

- **θ**：全部参数，θ = (ψ, φ)
- **ψ**：特征提取器的参数
- **φ**：分类头的参数
- **P_S、P_T**：源分布、目标分布
- **ℓ_main**：主任务损失
- **ℓ_ssl**：自监督替代损失
- **η**：测试时的学习率
- **B**：批大小
- **W**：快速权重矩阵
- **k_t、v_t**：第 t 步的键与值
- **H**：损失的海森矩阵
- **ρ**：谱半径

## 术语

- **替代目标**（surrogate objective）：测试时用来替代真实风险的无标签损失
- **一步近似**（one-step approximation）：用一次梯度下降近似内层最优解
- **不动点**（fixed point）：更新停止的位置，梯度为零
- **谱半径**（spectral radius）：雅可比矩阵特征值的最大模，决定稳定性
- **动态遗憾**（dynamic regret）：与逐轮最优解比较的遗憾
- **先验与后验**（prior / posterior）：PAC-Bayes 框架里的两个分布
- **特征漂移**（feature drift）：参数更新导致特征分布偏离源域
- **马氏距离**（Mahalanobis distance）：按协方差白化后的距离
- **退化解**（degenerate solution）：所有样本判成同一类等平凡解
- **锐度感知**（sharpness-aware）：让解落在平坦区域的方法
- **样本筛选**（sample selection）：按可靠性决定哪些样本参与更新
- **指数滑动平均**（EMA）：参数的慢速累积
- **快速权重**（fast weights）：推理时被更新的那份参数
- **内层模型**（inner model）：被在线训练的小模型
- **秩一更新**（rank-one update）：只改动一个方向的更新
- **delta 规则**（delta rule）：写入残差而非原值的更新规则
- **分块更新**（chunk-wise update）：按块做一次更新以提高并行度
- **惊讶度**（surprise）：用损失梯度度量的意外程度
- **动量与衰减**（momentum / decay）：记忆写入的惯性与遗忘
- **上下文并行**（context parallelism）：把长序列切到多设备上处理
- **原地更新**（in-place update）：直接更新模型已有参数
- **端到端**（end-to-end）：训练与推理使用同一目标
- **元学习**（meta-learning）：训练一个适合被快速调整的初始化
- **效应量**（effect size）：差异相对标准差的比值
- **自助法**（bootstrap）：重采样估计置信区间的方法
