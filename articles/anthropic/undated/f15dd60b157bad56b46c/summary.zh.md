---
article_id: f15dd60b157bad56b46c
source_content_hash: c901ff5f1505a72fa2fc76f0497eb8e105c1fbac4721e9c5a5db2eeccad724d3
generated_at: '2026-12-12T02:42:22+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: c901ff5f1505a72fa2fc
source_anchor: On Qwen3-8B, the improved NLA beats the original recipe on most of
  our evals.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-12T02:42:22+00:00'
  source_content_hash: c901ff5f1505a72fa2fc76f0497eb8e105c1fbac4721e9c5a5db2eeccad724d3
  reading_scope: full_text
---

# Circuits 2026年12月更新：改进自然语言自编码器与评测

博客介绍 Anthropic 可解释性团队对自然语言自编码器（NLAs）的改进：新方法读取多层激活并用学习的注意力层汇集上下文，使解释对文本细节更敏感，团队称内部使用中减少了 confabulation。评测方面基于审计任务构建了更高质量的 evals，测试 NLA 能否揭示潜在知识、识别模型是否被提示误导、发现编造内容。在 Qwen3-8B 上改进版在多数评测中超过原方法，且发现约 100 步之后继续 RL 收益急剧递减。

**阅读价值：**为 NLA 研究者提供两条被内部采用的具体改进方向（多层激活读取、注意力上下文汇集），以及可复用的审计型评测思路；文中附论文、LessWrong 长文和代码链接，可用于复现或改进自己的可解释性工具。

**证据与限制：**作者明确说明这是实验室分享性质的初步结果，而非成熟论文；改进效果仅在 Qwen3-8B 上评测，且 RL 收益递减的结论来自自建 evals；“减少 confabulation”为团队内部经验，未给定量数据。

[原文](https://transformer-circuits.pub/2026/december-update/index.html)
