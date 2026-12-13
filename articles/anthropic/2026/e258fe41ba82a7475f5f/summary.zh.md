---
article_id: e258fe41ba82a7475f5f
source_content_hash: 7343fe93662697af76ba13d4ada36fa95dee10206de0ec21d3eee6844b51f765
generated_at: '2026-12-13T12:33:27+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 7343fe93662697af76ba
source_anchor: the number of reasoning tokens extracted by distillers is consistently
  10 to 100 times lower
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:33:26+00:00'
  source_content_hash: 7343fe93662697af76ba13d4ada36fa95dee10206de0ec21d3eee6844b51f765
  reading_scope: full_text
---

# Anthropic 强化防御以应对针对 Claude 的蒸馏攻击

博客介绍 Anthropic 防范针对 Claude 的非法蒸馏攻击的新方法：preserved thinking 限制新 API 账户编辑上下文、两阶段分类器检测并拦截提取推理内容的请求、对反复尝试蒸馏的账户加强限流和封禁。官方数据显示分类器上线后蒸馏者提取的推理 token 降至原先的十分之一到百分之一，综合措施估计使收割数据减少约 90% 至 99%；在 SWE-bench Verified 上，用摘要后推理训练的模型得 71.8%，低于用完整推理训练的 80.4%。博客还以 GLM-5.3 和 Moonshot Kimi 的案例说明蒸馏带来的安全风险。

**阅读价值：**帮助模型开发者与推理平台了解蒸馏攻击的运作方式（被动抓取、主动提取、代理账号网络）、可部署的具体防御手段及其成本权衡，例如分类器误报率低于 0.1% 但需部分开发者更新集成、被封禁请求自 9 月 24 日起收费。

**证据与限制：**效果数据来自 Anthropic 自有平台上被提取推理 token 的估算及内部评测，属于企业自报结果；防御效果能否长期维持尚未验证，博客承认尚未遭遇高度复杂持久的规避尝试；涉及的第三方公司行为与 CAISSI 评估均为博客方陈述。

[原文](https://www.anthropic.com/news/distillation-defenses)
