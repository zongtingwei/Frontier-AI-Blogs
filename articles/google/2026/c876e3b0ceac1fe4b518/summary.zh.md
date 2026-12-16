---
article_id: c876e3b0ceac1fe4b518
source_content_hash: b86d75876a377dd0e95030f003e364291b26f205ec84db7cb19bca7db560e39c
generated_at: '2026-12-16T03:44:39+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: b86d75876a377dd0e950
source_anchor: It also lowers end-to-end API latency to 120-170 ms.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T03:44:39+00:00'
  source_content_hash: b86d75876a377dd0e95030f003e364291b26f205ec84db7cb19bca7db560e39c
  reading_scope: full_text
---

# Gemini Decision 2 的多模态决策模型与评测

博客介绍 Gemini Decision 2：它对文本、图像、音频、视频或 PDF 的共享输入，一步返回固定选项的概率分数，可并行处理是非、多选和量规评分。官方报告其在 Artificial Analysis Decision Index 以79分并列第一，端到端 API 延迟降至120–170 ms；当时每百万输入 token 收费0.10美元、输出免费。

**阅读价值：**适合批量合同与记录检查、音视频判断、技术内容评分、agent 路由与工具选择，以及搜索和 RAG 重排；共享输入每次请求只计费一次，便于估算多问题调用成本。

**证据与限制：**79分、延迟、演示及 Google 和早期采用者案例均为官方报告，不能视为独立验证或所有任务的效果保证；256K 等表现限于所述评测。价格、API 和企业公开预览是发布时状态，模型返回决策分数而非逐字生成文本。

[原文](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2)
