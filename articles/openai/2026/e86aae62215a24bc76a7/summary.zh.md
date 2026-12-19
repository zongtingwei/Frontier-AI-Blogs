---
article_id: e86aae62215a24bc76a7
source_content_hash: 85df1860aa439cec9f290bc45ebee91e629e0339610c90a84e0c6a782ff9fdd5
generated_at: '2026-12-19T06:30:25+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 85df1860aa439cec9f29
source_anchor: GPT‑6 Cyber achieved code execution in every trial under conditions
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:30:25+00:00'
  source_content_hash: 85df1860aa439cec9f290bc45ebee91e629e0339610c90a84e0c6a782ff9fdd5
  reading_scope: full_text
---

# 动态怪机编程：用 GPT-6 Cyber 在运行时动态定制 NGINX 漏洞利用

博客介绍一种名为 dynamic weird machine programming 的利用技术：在利用过程中让模型读取目标实时泄露的堆内存、结合 NGINX 源码判断运行状态并动态选择下一步动作，而不再依赖预先写死的利用脚本。在对 Ikotas Labs 报告的 NGINX HTTP/2 漏洞（CVE-2026-123007）的测试中，硬编码利用在 Rocky Linux 高负载服务器上每次都中止，而使用 GPT-6 Cyber 的 agentic 利用在同一条件下每次都实现代码执行，且可运行时判断 AVX-512 支持。官方建议防御者将 AI 辅助测试纳入漏洞分级并据此修订 CVSS 评分。

**阅读价值：**帮助安全团队重新评估漏洞实际可利用性：影响≈利用可靠性×暴露系统数量×系统重要性，可作为漏洞修复优先级排序的参考框架；文末给出具体防御措施，包括升级到 NGINX 1.31.9 或 1.30.7、使用 Shirudo 测试临时防护、以及用内存安全语言重写遗留代码。

**证据与限制：**结果来自官方在自建 Rocky Linux 测试环境对一个 NGINX HTTP/2 漏洞的测试，由有经验研究人员引导，未覆盖其他漏洞、应用或环境的验证；报告时间为博客发布当时，GPT-6 Cyber 及相关产品（Aardvark、Codex Security、Daybreak、Shirudo）的可用性以后续官方信息为准；官方声称计划共享可利用性评估与测试工具，但截至博客发布尚未发布。

[原文](https://openai.com/index/dynamic-weird-machine-programming)
