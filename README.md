# 测试时训练技术

> 模型部署之后，还能不能继续学

这套书讲测试时训练（test-time training）。核心问题只有一个，模型训练完成、部署上线之后，遇到没有见过的输入、又没有标签可用，能不能靠输入本身继续调整自己。围绕这个问题，视觉领域的测试时自适应、序列建模里的 TTT 层、大模型推理阶段的自我改进，长成了三条既平行又互有交叠的技术路线。

两册分开写。入门篇铺概念，讲清问题从哪里来、主要方法各在做什么、整张地图怎么划分，读起来不需要推导。精通篇进机制，把目标函数、梯度近似、崩溃成因、TTT 层的实现和评测协议拆开讲，适合要动手复现或读原始论文的读者。

作者：Dr. Dezeming　·　2026

**在线阅读**：[在线阅读站](https://ai-crystal.github.io/Test-Time-Training/)　·　**仓库**：[GitHub 仓库](https://github.com/ai-crystal/Test-Time-Training)

## 分册

| 册 | 书名 | 一句话 | 页数 | 在线阅读 | PDF |
| --- | --- | --- | ---: | --- | --- |
| 01 | [入门篇](books/beginner/README.md) | 从分布漂移讲到测试时学习，一张能看懂的全景地图 | 43 | [阅读](books/beginner/README.md) | <a href="output/test-time-training-beginner.pdf" target="_blank" rel="noopener" data-router-ignore>下载</a> |
| 02 | [精通篇](books/mastery/README.md) | 目标函数、稳定性与工程实现，进入机制内部 | 43 | [阅读](books/mastery/README.md) | <a href="output/test-time-training-mastery.pdf" target="_blank" rel="noopener" data-router-ignore>下载</a> |

## 怎么读

- 只想弄清这个概念在讲什么，读入门篇第 1 章到第 3 章，半小时能建立框架。
- 做视觉方向的研究或工程，入门篇通读，再挑精通篇的第 4 章到第 6 章看稳定性问题。
- 做大模型与长上下文，直接看入门篇第 8 章、第 9 章，然后跳到精通篇第 7 章和第 8 章。
- 准备复现论文，从精通篇第 7、9、10 章的实现细节入手，遇到术语回入门篇查。

## 许可

本系列文字与插图采用 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) 许可发布，转载请注明作者与出处。书中引用的论文、数据集与模型归各自作者所有。

---

作者：Dr. Dezeming　·　2026
