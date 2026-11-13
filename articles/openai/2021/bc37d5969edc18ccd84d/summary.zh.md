---
article_id: bc37d5969edc18ccd84d
source_content_hash: 3b09bd3474e7d0595e43a4ebf079eff3dfc1d321cb33061997b9123d28829618
generated_at: '2026-11-13T07:47:56+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 650c41e2d875e5
source_anchor: We show that scaling a simple pre-training task is sufficient to achieve
  competitive zero-shot performance
validation: schema, Chinese text, exact source anchor, source version
---

# CLIP：连接文本与图像

文章介绍CLIP通过互联网图文配对进行对比学习，再用自然语言类别描述构建零样本图像分类器，无需针对每项任务重新训练。官方在30多个数据集上评估其迁移能力，并报告零样本ImageNet表现可匹敌原始ResNet‑50，所测鲁棒性差距最多缩小75%。文章也指出，类别措辞和标签集合会同时影响准确率与偏差。

**阅读价值：**为开放类别图像分类和跨数据集评估提供方法参考，说明应同时检查零样本迁移、提示设计与标签引入的偏差。

**证据与限制：**计数、距离判断、细粒度分类及预训练分布外图像仍是弱项；基准结果不保证真实部署表现，也不能消除隐私和监控风险。

[原文](https://openai.com/index/clip)
