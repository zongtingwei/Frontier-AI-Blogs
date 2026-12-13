# Anthropic 强化防御以应对针对 Claude 的蒸馏攻击

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-10-12

博客介绍 Anthropic 防范针对 Claude 的非法蒸馏攻击的新方法：preserved thinking 限制新 API 账户编辑上下文、两阶段分类器检测并拦截提取推理内容的请求、对反复尝试蒸馏的账户加强限流和封禁。官方数据显示分类器上线后蒸馏者提取的推理 token 降至原先的十分之一到百分之一，综合措施估计使收割数据减少约 90% 至 99%；在 SWE-bench Verified 上，用摘要后推理训练的模型得 71.8%，低于用完整推理训练的 80.4%。博客还以 GLM-5.3 和 Moonshot Kimi 的案例说明蒸馏带来的安全风险。

### 用途

帮助模型开发者与推理平台了解蒸馏攻击的运作方式（被动抓取、主动提取、代理账号网络）、可部署的具体防御手段及其成本权衡，例如分类器误报率低于 0.1% 但需部分开发者更新集成、被封禁请求自 9 月 24 日起收费。

### 证据与限制

效果数据来自 Anthropic 自有平台上被提取推理 token 的估算及内部评测，属于企业自报结果；防御效果能否长期维持尚未验证，博客承认尚未遭遇高度复杂持久的规避尝试；涉及的第三方公司行为与 CAISSI 评估均为博客方陈述。

[原文](https://www.anthropic.com/news/distillation-defenses)
