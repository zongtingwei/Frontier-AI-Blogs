---
article_id: 1ba3fcaab107998af90d
source_content_hash: d45135d9ca179e1b80dbd92732d445e8989eb771d843d79a3511663b1c46a9af
generated_at: '2026-11-16T12:47:31+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: d45135d9ca179e1b80db
source_anchor: it has now become the top-10 in the leaderboard
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:47:31+00:00'
  source_content_hash: d45135d9ca179e1b80dbd92732d445e8989eb771d843d79a3511663b1c46a9af
  reading_scope: full_text
---

# Qwen-Max-0428 发布说明：闭源旗舰模型进入 Arena 前十

这是一篇很短的发布说明，博客介绍当时推出面向聊天服务的指令微调模型 Qwen-Max-0428。该模型通过 Chatbot Arena 提供使用并进入排行榜前十，官方 MT-Bench 得分 8.96、Arena 得分 1186，超过此前最大的 Qwen1.5-110B-Chat（8.88/1172）。模型可通过 DashScope API（兼容 OpenAI API 格式）、Hugging Face Space 演示以及通义网页和 App（限中国大陆）使用。

**阅读价值：**记录 Qwen-Max-0428 当时的评测分数与可用渠道，附 DashScope 兼容 OpenAI 格式的调用代码示例，可用于了解该闭源模型当年的接口方式与对比基线。

**证据与限制：**内容仅为简短公告，未披露模型参数、架构或训练细节；MT-Bench 与 Arena 分数为官方报告，未说明评测条件；文中链接与服务状态为发布时信息。

[原文](https://qwenlm.github.io/blog/qwen-max-0428)
