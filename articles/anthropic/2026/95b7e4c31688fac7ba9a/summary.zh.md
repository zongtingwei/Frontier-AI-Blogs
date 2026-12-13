---
article_id: 95b7e4c31688fac7ba9a
source_content_hash: a729d99be39805d7aea8b87ce4082d868cf39e0da55c9d0b006a82407bd71e04
generated_at: '2026-12-13T12:35:50+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: a729d99be39805d7aea8
source_anchor: Mythos Preview is capable of identifying and then exploiting zero-day
  vulnerabilities in every major operating system
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:35:50+00:00'
  source_content_hash: a729d99be39805d7aea8b87ce4082d868cf39e0da55c9d0b006a82407bd71e04
  reading_scope: full_text
---

# Claude Mythos Preview 网络安全能力评测：零日漏洞发现与利用

Anthropic 官方报告称 Claude Mythos Preview 在网络安全任务上能力突出：能在主要操作系统和浏览器中发现并利用零日漏洞，并在 OpenBSD、FFmpeg、FreeBSD 等案例中自主完成漏洞发现到 exploit 构建的全流程。报告中给出与 Opus 4.6 的对比（如 Firefox JS 引擎 exploit 实验）、OSS-Fuzz 内部基准结果，以及针对已修补 Linux 内核 N-day 漏洞的两个自主提权 exploit 详解。由于超过 99% 的发现尚未修补，博客用 SHA-3 承诺机制为未公开漏洞背书，并附上给防御者的建议。

**阅读价值：**安全研究者可了解其漏洞发现 agentic 脚手架设计（文件优先级排序、并行多实例、最终 bug 确认代理）、典型案例的技术细节（如 OpenBSD SACK 空指针崩溃、FreeBSD NFS ROP 提权），以及报告末尾针对补丁周期、漏洞披露流程、事件响应自动化的具体防御建议。

**证据与限制：**数据为 Anthropic 自报的内部评测结果，多数漏洞因协调披露流程未公开、细节无法独立验证；对内存安全漏洞可通过 Address Sanitizer 等确认，但逻辑漏洞缺乏完美验证手段；N-day exploit 基于已修补一年以上的漏洞且需 NET_ADMIN 权限，零日部分以 SHA-3 哈希承诺代替公开证据。

[原文](https://www.anthropic.com/research/mythos-preview)
