---
article_id: e258fe41ba82a7475f5f
source_content_hash: 076a592481e7e6dd75270bd223c4880ad4ba8eda3c55bf68903f6a697cbc2c5f
generated_at: '2026-11-13T06:22:56+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: d8b9278b977c4a
source_anchor: the number of reasoning tokens extracted by distillers is consistently
  10 to 100 times lower
validation: schema, Chinese text, exact source anchor, source version
---

# 加强对模型蒸馏攻击的防御

文章介绍 Anthropic 针对未经授权提取 Claude 能力的蒸馏活动所采用的三类措施：限制推理内容流转、使用两阶段分类器阻断提取，以及通过限流、封号和收费增加重复尝试成本。官方估计，新防护上线后，自有平台被提取的推理 token 数量下降约九成至九成九。文章也报告推理摘要会削弱蒸馏训练效果，并承认防护导致部分合法集成需要修改，且仍会误拦请求。

**阅读价值：**为模型服务商提供围绕推理内容访问控制、行为检测和账户治理的防御参考，并展示如何用提取量及下游训练效果衡量措施影响。

**证据与限制：**效果是厂商对自有平台的估计，持续性未知，且尚未经历高度复杂、持续的绕过尝试；针对其他企业的指控属于 Anthropic 的陈述，文内未提供独立核验。

[原文](https://www.anthropic.com/news/distillation-defenses)
