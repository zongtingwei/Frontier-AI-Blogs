---
article_id: 82c2b342eded3439bc50
source_content_hash: b8b17ed59ade1a51c22c180ddbf545819dd05b31023052f8204e291b667c070d
generated_at: '2026-11-13T08:07:26+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 9ac00a1ed1a520
source_anchor: The implementation of Garçon is relatively straightforward, encompassing
  around 1,000 lines of code
validation: schema, Chinese text, exact source anchor, source version
---

# Garçon：面向分布式模型可解释性研究的基础设施

文章介绍 Anthropic 当时用于可解释性研究的 Garçon，使研究者能从笔记本或脚本连接跨多台机器运行的模型，读取激活、修改内部张量并执行消融和梯度分析。其探针接口支持服务器端计算与持久化统计，减少大规模实验的数据传输。系统还通过共享常驻模型服务缩短实验启动等待，将交互式探索的灵活性与多GPU计算结合。

**阅读价值：**为大型模型研究工具提供设计参考，包括按需采集激活、服务器端聚合、统一远程接口，以及在灵活性和通信开销之间取舍。

**证据与限制：**实现高度依赖 Anthropic 自身模型代码和分布式基础设施，不能视为可直接部署的通用软件；文中未提供系统性性能基准。

[原文](https://transformer-circuits.pub/2021/garcon/index.html)
