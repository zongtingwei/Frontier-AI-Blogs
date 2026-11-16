---
article_id: f6a301346a05e615cdbc
source_content_hash: 5b8186cfb4c8d933900d65a0f339fb0a8e48ba51f439ff1d0280d5b95ae560e5
generated_at: '2026-11-16T06:29:32+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 5b8186cfb4c8d933900d
source_anchor: we proved security properties at the assembly code level (RISC-V) in
  over 100 real-world
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T06:29:32+00:00'
  source_content_hash: 5b8186cfb4c8d933900d65a0f339fb0a8e48ba51f439ff1d0280d5b95ae560e5
  reading_scope: full_text
---

# LLM 使形式化软件验证在大规模上可行

Anthropic 与 Theorem 合作，用 Claude 将 Google OSS-Fuzz 的模糊测试自动转为形式化规范，在 RISC-V 汇编层面证明其永不崩溃。数周内为 123 个开源库的 239 个入口点完成证明，生成约 1.8 亿行 Rocq 证明；过程中发现并修复了数百个漏洞，包括模糊测试难以触达的大输入越界写、多年潜伏的逻辑漏洞，并重新发现 CVE-2026-56132。博客还介绍了 zlib 规范证明、Rust 版 Python 解释器验证等其他案例。

**阅读价值：**了解如何把现有模糊测试转成可证明的规范、LLM 辅助形式化验证的流程与成本（如共享工作区节省 17% token）、以及“已证明不等于无漏洞”的信任边界分析；证明与语义模型已开源，可复用于自有项目验证。

**证据与限制：**证明仅覆盖特定假设：单线程静态 RISC-V 二进制、musl libc、64 MB 以内输入、Linux 固定内存预算；未覆盖全部入口点与死代码，ASan 也无法检测所有内存安全问题；规范或机器语义与现实的偏差处仍可能存在漏洞。模型效率对比（Opus 5.5 比 Opus 5 少约 40% token）基于 36 个小任务的官方自报数据。

[原文](https://www.anthropic.com/research/formal-verification)
