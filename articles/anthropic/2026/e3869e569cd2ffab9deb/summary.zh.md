---
article_id: e3869e569cd2ffab9deb
source_content_hash: fefcd44238a4ac127cff73b5c5aeb148c0dce5e3d9835dfd469db0191c34b8b6
generated_at: '2026-12-22T05:56:54+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: fefcd44238a4ac127cff
source_anchor: Opus 5.6 can work for hours with little steering on complex jobs
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T05:56:54+00:00'
  source_content_hash: fefcd44238a4ac127cff73b5c5aeb148c0dce5e3d9835dfd469db0191c34b8b6
  reading_scope: full_text
---

# Claude Opus 5.6 与 Sonnet 5.6 发布更新

官方 changelog 介绍 Claude Opus 5.6 和 Sonnet 5.6 上线，在编码与专业工作上较 5.5 版本有所改进。Opus 5.6 可在少量引导下长时间处理复杂任务，如审计大型代码库或追踪故障根因，并提升对图表、示意图和 3D 设计的理解；Sonnet 5.6 面向日常编码与高频任务，如修 bug、写报告和填表单。两款模型在 Claude 应用和 Claude Code 付费计划可用，Sonnet 5.6 在 Free 计划的 Claude 应用可用；Enterprise 默认关闭，需所有者在 Organization settings > Models 中开启，1 月 5 日将按当前设置更新默认。

**阅读价值：**开发者可据此选用模型 ID（claude-opus-5-6、claude-sonnet-5-6）与价格信息（与 5.5 相同），企业用户可了解模型默认关闭及开启方式，便于迁移和配置。

**证据与限制：**为官方发布说明，性能改进为厂商自述，未附评测数据。平台行为有变化：结构化输出不再保证 schema 匹配，thinking 摘要不再流式，Sonnet 5.6 的 thinking 始终开启；Opus 5.6 的 ZDR 仅面向符合条件的特定企业客户。

[原文](https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6)
