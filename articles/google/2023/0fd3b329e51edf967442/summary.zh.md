---
article_id: 0fd3b329e51edf967442
source_content_hash: 185b9fe2541d11188a6ec6ffc1810be50f3dc65cc7a1a694d115c467ef587839
generated_at: '2026-11-16T11:27:45+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 185b9fe2541d11188a6e
source_anchor: They include prompt attacks, training data extraction, backdooring
  the model, adversarial examples, data poisoning and exfiltration.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:27:43+00:00'
  source_content_hash: 185b9fe2541d11188a6ec6ffc1810be50f3dc65cc7a1a694d115c467ef587839
  reading_scope: full_text
---

# Google 介绍 AI 红队的攻击模拟与实践经验

博客介绍支持 SAIF 的专门 AI 红队及相关报告：团队结合传统攻击模拟、AI 专业知识和威胁情报，将研究方法应用于实际产品，测试提示攻击、训练数据提取、模型后门、对抗样本、数据投毒和数据外泄。官方表示演练发现了潜在弱点，并总结应将发现反馈至研发流程、保留传统安全控制与检测能力；部分攻击没有简单修复办法，需要持续开展演练。

**阅读价值：**可作为设计 AI 红队测试范围和团队能力要求的参考，将安全、隐私及滥用问题的发现连接到产品修复与研究任务。

**证据与限制：**正文主要概述报告及官方早期经验，未给出攻击成功率、测试规模或量化风险下降；不能将发现弱点等同于已彻底修复或证明系统安全。

[原文](https://blog.google/innovation-and-ai/technology/safety-security/googles-ai-red-team-the-ethical-hackers-making-ai-safer)
