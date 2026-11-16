# TF-Replicator：面向研究者的分布式机器学习库

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2019.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2019-03-07

博客介绍当时的 TF-Replicator：用类似单设备 TensorFlow 的输入函数和步进函数，将模型扩展到 GPU 与 Cloud TPU，并通过优化器封装跨设备累积梯度，以 all_reduce、broadcast 支持更一般通信。其实现采用图内复制，先独立构建各设备子图并留下通信占位符，再用图重写连接跨设备计算。该编程模型当时已开源并入 tf.distribute.Strategy；官方案例称 BigGAN 以 2048 批量在最多 512 个 TPUv3 核心上训练。

### 用途

可用于理解研究型分布式训练 API 的抽象、跨设备梯度与通用通信设计，以及在非线程安全图构建环境下用占位符和图重写实现图内复制的方法。

### 证据与限制

这是当时 DeepMind 的工程介绍，硬件规模与 BigGAN 用法属于官方案例，并未提供与其他分布式框架的系统性能对比。API 已并入 TensorFlow 的表述具有历史时点性，不能据此推断原始库今天仍独立维护或可直接使用。

[原文](https://deepmind.google/blog/tf-replicator-distributed-machine-learning-for-researchers)
