# 测试时训练技术

> 模型部署之后，还能不能继续学

这套书讲测试时训练。核心问题只有一个：模型训练完成、部署上线之后，遇到没见过的输入、又没有标签可用，能不能靠输入本身继续调整自己。

视觉领域的测试时自适应、序列建模里的 TTT 层、大模型推理阶段的自我改进，长成了三条既平行又互有交叠的路线。入门篇讲概念，精通篇讲实现。

作者：Dr. Dezeming　·　2026

**在线阅读**：[在线阅读站](https://ai-crystal.github.io/Test-Time-Training/)　·　**仓库**：[GitHub 仓库](https://github.com/ai-crystal/Test-Time-Training)

## 分册

| 册 | 书名 | 一句话 | 页数 | 在线阅读 | PDF |
| --- | --- | --- | ---: | --- | --- |
| 01 | [入门篇](books/beginner/README.md) | 从分布漂移讲到测试时学习，把几条路线分清楚 | 216 | [阅读](books/beginner/README.md) | <a href="https://ai-crystal.github.io/Test-Time-Training/output/v1-beginner.pdf" target="_blank" rel="noopener" data-router-ignore>下载</a> |
| 02 | [精通篇](books/mastery/README.md) | 目标函数、稳定性与工程实现 | 260 | [阅读](books/mastery/README.md) | <a href="https://ai-crystal.github.io/Test-Time-Training/output/v2-mastery.pdf" target="_blank" rel="noopener" data-router-ignore>下载</a> |

## 怎么读

- 只想弄清概念：读入门篇第 1 到 3 章，半小时能建立框架。
- 做视觉方向：入门篇通读，再挑精通篇第 4 到 6 章看稳定性。
- 做大模型与长上下文：入门篇第 8、9 章，然后跳到精通篇第 7、8 章。
- 准备复现论文：从精通篇第 7、9、10 章的实现细节入手。

## 许可

本系列文字与插图采用 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) 许可发布，转载请注明作者与出处。书中引用的论文、数据集与模型归各自作者所有。

---

作者：Dr. Dezeming　·　2026
