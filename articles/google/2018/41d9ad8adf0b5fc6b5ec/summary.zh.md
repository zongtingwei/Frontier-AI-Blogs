---
article_id: 41d9ad8adf0b5fc6b5ec
source_content_hash: ada8205caf66de41676841e590f913fbfa7a5280d03014197cd2ec249e81234a
generated_at: '2026-11-16T13:03:32+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: ada8205caf66de416768
source_anchor: With Retpoline, we could protect our infrastructure at compile-time
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:03:32+00:00'
  source_content_hash: ada8205caf66de41676841e590f913fbfa7a5280d03014197cd2ec249e81234a
  reading_scope: full_text
---

# 在不影响性能的情况下保护 Google Cloud 客户

博客进一步说明 Google 如何缓解 Meltdown 与 Spectre 三类推测执行漏洞。Google 在生产基础设施中部署 Variant 1 和 Variant 3 的方案，并用 Retpoline 在编译期修改二进制以防御 Variant 2，无需修改源代码或关闭推测执行；官方报告称截至当时所有 GCP 服务均已覆盖已知变体，且未观察到客户支持工单或可感知的性能下降。

**阅读价值：**可作为研究编译期安全缓解、Retpoline 原理、云基础设施分层防御和无停机部署经验的历史案例。

**证据与限制：**性能和覆盖范围是 Google 对自身平台的内部测量与报告，不能直接推广到其他硬件、编译器、云平台或应用负载；文章也不构成当前漏洞状态。

[原文](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/protecting-our-google-cloud-customers-new-vulnerabilities-without-impacting-performance)
