---
article_id: bd0d7e7c23da9d53f7b1
source_content_hash: 1ba510b6d4bf60bde7bc6dccbdd8b08ab56d09cc98c4243a8801ca49d569c835
generated_at: '2026-11-16T11:21:28+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 1ba510b6d4bf60bde7bc
source_anchor: Gemma 3 comes in a range of sizes (1B, 4B, 12B and 27B)
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:21:28+00:00'
  source_content_hash: 1ba510b6d4bf60bde7bc6dccbdd8b08ab56d09cc98c4243a8801ca49d569c835
  reading_scope: full_text
---

# Gemma 3 开放模型发布：多模态、长上下文与图像安全检查

博客介绍 Gemma 3 开放模型系列，提供1B、4B、12B和27B规模，并介绍图文及短视频理解、128k上下文、函数调用、结构化输出和官方量化版本。官方报告其在 LMArena 初步人类偏好评测中超过部分更大模型，支持超过35种语言的开箱使用及超过140种语言的预训练覆盖；同期推出4B图像安全检查模型 ShieldGemma 2，标注危险、色情和暴力内容。

**阅读价值：**可作为按硬件条件选择开放模型、规划多语言或多模态应用，以及接入图像安全分类的参考，文章还列出微调工具与部署入口。

**证据与限制：**排名依据初步人类偏好评测，不能代表所有任务性能；正文称27B模型只需单个GPU，但所附图片替代文本写为8个GPU，来源内部不一致。文章未逐一说明各规模的能力边界，安全结论也限于官方所述评估。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/gemma-3)
