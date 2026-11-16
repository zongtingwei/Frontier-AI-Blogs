# 用合成梯度解耦神经网络训练

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2016.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2016-08-29

博客介绍Decoupled Neural Interfaces（DNI）：用仅依据局部激活预测误差梯度的模型，替代模块更新时对完整反向传播的等待，支持异步、分布式训练。论文实验中，逐层解耦的CIFAR-10卷积网络达到与反向传播相同准确率；在Penn Treebank字符预测上，8步展开的DNI RNN获得40步模型的长期依赖能力，官方报告其按数据量和单GPU实际时间均快一倍。

### 用途

适合研究模块化网络、截断BPTT和层级RNN的训练瓶颈，也可据此评估用轻量梯度预测器换取更新独立性的方案。

### 证据与限制

DNI并未消除真实梯度信息，它通过合成梯度模型的损失较慢回传；结论来自论文中的特定任务与配置，不能据此推定所有架构都有同等准确率或提速。

[原文](https://deepmind.google/blog/decoupled-neural-interfaces-using-synthetic-gradients)
