---
article_id: 1ab20c13e7362050f5c1
source_content_hash: 624e7edb49c13a5c701b781cd64ea0208d8d2582aa7a12473e2d480e7b386f48
generated_at: '2026-11-16T11:06:23+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 624e7edb49c13a5c701b
source_anchor: reduced the number of false positives by 25% for a large, de-identified
  UK mammography dataset
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:06:23+00:00'
  source_content_hash: 624e7edb49c13a5c701b781cd64ea0208d8d2582aa7a12473e2d480e7b386f48
  reading_scope: full_text
---

# CoDoC：学习何时采用 AI 预测、何时转交临床医生

博客介绍 DeepMind 与 Google Research 发表于 Nature Medicine 的 CoDoC（Complementarity-driven Deferral-to-Clinical Workflow），一种无需改动底层预测 AI 模型的附加系统。它仅以 AI 置信度分数、临床医生判读和真值三个输入进行训练（通常只需几百个样本，且不需要访问医学图像），学习在 AI 更准确时采纳 AI 判断、否则转交医生。在使用历史去标识数据的理论评估中，CoDoC 在英国乳腺 X 光数据集上将假阳性减少 25% 且未漏掉真阳性，并可在模拟中将需医生阅片的病例减少三分之二，还展示了结核病胸片分诊的假设性改进。

**阅读价值：**为医疗 AI 开发者提供人机协同的轻量方案参考：兼容专有模型、无需重新设计模型，代码已开源，可用于研究何时信任 AI、何时 defer 给临床医生的流程设计。

**证据与限制：**研究为纯理论，仅基于历史去标识数据，未在真实临床环境进行；博客明确指出，进入真实医疗场景还需理解医患互动并针对具体 AI 工具和设置做验证；减少阅片量的结果来自允许 AI 自主行动的模拟假设。

[原文](https://deepmind.google/blog/codoc-developing-reliable-ai-tools-for-healthcare)
