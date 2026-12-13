---
article_id: 4a0e0cde48f1cda8ea4d
source_content_hash: 2129af040d83f46ce802d09efaaf8ccb1bc995a27dcc91ebf49661046024bbba
generated_at: '2026-12-13T12:37:23+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 2129af040d83f46ce802
source_anchor: three infrastructure bugs intermittently degraded Claude's response
  quality
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:37:23+00:00'
  source_content_hash: 2129af040d83f46ce802d09efaaf8ccb1bc995a27dcc91ebf49661046024bbba
  reading_scope: full_text
---

# Anthropic 复盘影响 Claude 响应质量的三个基础设施 bug

Anthropic 官方复盘 8 月至 9 月初三个间歇性降低 Claude 响应质量的基础设施 bug：一是 8 月 5 日起部分 Sonnet 4 请求被错误路由到 1M token 上下文服务器，8 月 31 日高峰时影响 16% 的 Sonnet 4 请求；二是 8 月 25 日 TPU 部署配置错误导致输出损坏（英文提问中偶现泰文或中文字符）；三是 approximate top-k 的 XLA:TPU 编译器 bug，已确认影响 Haiku 3.5。官方声明从不因需求、时段或服务器负载降低模型质量，并说明各 bug 的修复时间（如路由修复于 9 月 4 日部署）及检测困难的原因。

**阅读价值：**了解大规模多平台（AWS Trainium、NVIDIA GPU、Google TPU）模型服务中路由、采样与编译器层面的真实故障案例，以及 XLA 精度不匹配与 approximate top-k 的技术细节，可用于运维设计、评测体系建设与故障排查参考。

**证据与限制：**属官方事后复盘，时间线、影响比例与受影响模型范围均为 Anthropic 自报；Sonnet 4 和 Opus 3 上该编译器 bug 未被复现，仅为预防性回滚；部分平台（Amazon Bedrock、Vertex AI）受影响程度差异较大，且为历史事件描述，不代表当前状态。

[原文](https://www.anthropic.com/research/a-postmortem-of-three-recent-issues)
