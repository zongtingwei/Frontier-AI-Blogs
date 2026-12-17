---
article_id: 624afa75f327c5f9ad8d
source_content_hash: 0ce2230f15a5d23b1bf59542a8c9df28f6da809bc74cdf43db196c27162ac04f
generated_at: '2026-12-17T05:36:42+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 0ce2230f15a5d23b1bf5
source_anchor: Titanium is available to approved partners through the new
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-17T05:36:42+00:00'
  source_content_hash: 0ce2230f15a5d23b1bf59542a8c9df28f6da809bc74cdf43db196c27162ac04f
  reading_scope: full_text
---

# Gemini Titanium 网络防御模型与 Fairwind Beacon

博客介绍，Gemini Titanium 当时作为网络防御模型，仅通过 Fairwind Beacon 向经审查合作伙伴开放，覆盖漏洞发现、利用验证、渗透测试、修补、逆向、SecOps 和 AI 红队。官方报告其 SEC-bench Pro pass@1 为 92.2%、ExploitBench PLUS Chrome ACE 为 63.5%、SRE-Bench 为 99.2%，真实告警和模拟根因分析准确率分别为 85.2% 和 79.9%；Chrome、Wiz、Mandiant 等测试还报告漏洞发现、修复和攻击链执行提升，五组研究人员在 48 小时内报告逾 100 个零日。接入当时定价为每百万输入、输出 token 分别为 6、30 美元，并配套审查、内置保护和提示注入防护。

**阅读价值：**为获授权的安全团队提供漏洞研究、自动修补、二进制分析、告警分诊和 AI 系统红队测试的模型选型及基准参考。

**证据与限制：**结果主要来自 Google 及合作伙伴自报，部分基于模拟网络、授权环境或内部基准，不能推定在所有生产系统均有同等效果；零日发现当时正走负责任披露流程，模型也并非公开通用访问。

[原文](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense)
