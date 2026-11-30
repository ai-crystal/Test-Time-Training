# 精通篇

> 目标函数、稳定性与工程实现

入门篇讲的是"有哪些方法"，这一册讲"为什么这样设计"。从分布偏移的形式化开始，推导一步梯度近似的误差，分析特征漂移与归一化统计量的作用边界，把熵最小化为什么崩溃算清楚，再把 TTT 层的读写循环写成矩阵形式，推出它与线性注意力的对偶。最后落到工程，讲大模型上的原地更新、上下文并行，以及评测协议里那些容易出问题的地方。

读这一册需要一点线性代数与概率的基础，公式不多，但每一处都值得跟着推一遍。

共 12 章 · 260 页

[从第 1 章开始](chapters/ch01.md)　·　<a href="https://ai-crystal.github.io/Test-Time-Training/output/v2-mastery.pdf" target="_blank" rel="noopener" data-router-ignore>下载本册 PDF</a>

## 目录

- [前言](front/preface.md)
- [第 1 章　形式化：分布偏移、在线学习与目标函数](chapters/ch01.md)
- [第 2 章　一步梯度近似与损失设计](chapters/ch02.md)
- [第 3 章　特征对齐与在线记忆](chapters/ch03.md)
- [第 4 章　归一化统计量的自适应](chapters/ch04.md)
- [第 5 章　从熵最小化到可靠自适应](chapters/ch05.md)
- [第 6 章　崩溃机理与稳定性分析](chapters/ch06.md)
- [第 7 章　TTT 层：内外循环与线性注意力对偶](chapters/ch07.md)
- [第 8 章　记忆模块与长上下文](chapters/ch08.md)
- [第 9 章　视觉 Transformer 的 TTT 实现](chapters/ch09.md)
- [第 10 章　大模型的测试时训练实现](chapters/ch10.md)
- [第 11 章　评测协议与统计](chapters/ch11.md)
- [第 12 章　开放问题与研究前沿](chapters/ch12.md)

### 附录

- [附录　符号与术语](appendix/glossary.md)

---

[返回系列首页](../../README.md)
