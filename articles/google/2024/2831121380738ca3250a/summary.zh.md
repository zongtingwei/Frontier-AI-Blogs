---
article_id: 2831121380738ca3250a
source_content_hash: c11b71d4a7835cbed4dc68770771cdb8271fcbb93d9c60f09c0d4d1b869f9aa6
generated_at: '2026-11-16T11:27:57+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: c11b71d4a7835cbed4dc
source_anchor: we ground our security design by defining properties that we expect
  to always hold for a system
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:27:56+00:00'
  source_content_hash: c11b71d4a7835cbed4dc68770771cdb8271fcbb93d9c60f09c0d4d1b869f9aa6
  reading_scope: full_text
---

# 通过安全设计与内存安全减少软件漏洞

博客介绍 Google 的安全设计报告，提出以用户为中心、将开发者也视为用户、定义安全不变量，以及确保系统可理解和可验证四项原则，将安全要求贯穿设计、开发和部署。文章主张由开发生态承担更多安全责任，通过内存安全语言减少整类漏洞，并介绍扩大相关语言使用、向 Rust 基金会资助100万美元及支持 Rust 进入 Linux 内核的投入。

**阅读价值：**可将四项原则转化为架构评审问题、开发工具默认设置和安全不变量检查，用于评估内存安全语言迁移及开发生态改进方案。

**证据与限制：**本文提供原则与公司实践方向，未给出漏洞减少比例、对照实验或迁移成本；内存安全措施针对相应漏洞类别，不能据此推断能消除全部软件风险。

[原文](https://blog.google/innovation-and-ai/technology/safety-security/tackling-cybersecurity-vulnerabilities-through-secure-by-design)
