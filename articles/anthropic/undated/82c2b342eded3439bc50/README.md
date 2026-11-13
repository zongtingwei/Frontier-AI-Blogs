# Garçon：面向分布式模型可解释性研究的基础设施

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

文章介绍 Anthropic 当时用于可解释性研究的 Garçon，使研究者能从笔记本或脚本连接跨多台机器运行的模型，读取激活、修改内部张量并执行消融和梯度分析。其探针接口支持服务器端计算与持久化统计，减少大规模实验的数据传输。系统还通过共享常驻模型服务缩短实验启动等待，将交互式探索的灵活性与多GPU计算结合。

### 用途

为大型模型研究工具提供设计参考，包括按需采集激活、服务器端聚合、统一远程接口，以及在灵活性和通信开销之间取舍。

### 证据与限制

实现高度依赖 Anthropic 自身模型代码和分布式基础设施，不能视为可直接部署的通用软件；文中未提供系统性性能基准。

[原文](https://transformer-circuits.pub/2021/garcon/index.html)
