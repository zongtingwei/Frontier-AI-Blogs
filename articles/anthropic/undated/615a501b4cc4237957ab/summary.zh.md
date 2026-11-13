---
article_id: 615a501b4cc4237957ab
source_content_hash: 8610a15ac23f3b185c96dade9c3a3342dcfe4553469983ad6b0137b116f350a6
generated_at: '2026-11-13T08:10:05+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 8841fbcccb6aee
source_anchor: 'Crosscoders produce shared features across layers and even models.
  They have several applications:'
validation: schema, Chinese text, exact source anchor, source version
---

# 稀疏 Crosscoder：识别跨层特征与比较模型差异

研究介绍同时读取和重建多个层或模型激活的稀疏 crosscoder，用共享特征描述跨层结构与模型差异。18层模型实验显示，相同总特征数下其评估损失优于逐层稀疏自编码器，整体激活表示也更简洁，但达到相同损失所需训练计算更多。对 Claude 3 Sonnet 及其基础模型的初步比较分离出共享和模型特有特征，不过多数特有特征尚难解释。

**阅读价值：**为研究跨层特征漂移、微调引起的表示变化和模型规模差异提供方法参考，也帮助区分字典特征效率、训练计算效率与整体表示稀疏性。

**证据与限制：**作者明确将其定位为初步研究，未系统验证特征可解释性；简化后的因果图可能偏离原模型机制，跨层相关结构也不能单独证明跨层叠加。

[原文](https://transformer-circuits.pub/2024/crosscoders/index.html)
