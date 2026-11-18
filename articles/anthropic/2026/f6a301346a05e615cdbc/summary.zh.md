---
article_id: f6a301346a05e615cdbc
source_content_hash: b0e1dbbba706b5cb304f4ebfcf3bb3f430bf34ccf1249bbb175e4055c0f3838d
generated_at: '2026-11-18T03:10:37+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: b0e1dbbba706b5cb304f
source_anchor: we proved security properties at the assembly code level (RISC-V) in
  over 100 real-world open-source software libraries
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-18T03:10:37+00:00'
  source_content_hash: b0e1dbbba706b5cb304f4ebfcf3bb3f430bf34ccf1249bbb175e4055c0f3838d
  reading_scope: full_text
---

# Claude 将形式化验证扩展到大规模生产级软件

Anthropic 与 Theorem 合作，用 Claude 将 OSS-Fuzz 的 fuzz 测试转为“任意输入（小于 64 MB）不崩溃”的规格，在 123 个开源库的 239 个入口点上生成 RISC-V 二进制级的不崩溃形式化证明，证明代码约 1.8 亿行 Rocq。过程中 Claude 发现并修复了数百个 fuzzer 难以触达的 bug（如约 20 MB 输入下的越界写），另做了 zlib 规格验证、Rust Python 解释器与 CPython 行为一致性（99.95%）等案例。证明由 Rocq 检查器机械验证，无需人工审查证明本身。

**阅读价值：**了解如何把现有 fuzz 测试自动转化为形式化规格并用 LLM 生成机器码级证明的完整工作流；官方公开了部分证明、RISC-V 与 Linux 语义及 Claude skill，开发者可复用或验证自己的代码；共享工作区复用证明可降低约 17% token 成本。

**证据与限制：**证明仅覆盖单线程、静态链接 musl libc 的 RISC-V 二进制，而多数实际部署在 x86/ARM 并动态链接 glibc；ASan 不检测所有内存安全问题，且未覆盖全部入口点，调用方误用库不在证明范围内。“已验证”不等于无 bug，剩余 bug 只可能在可信组件（Rocq、语义模型、定理陈述）或证明范围之外。token 消耗可达数亿级，成本效率仍是限制。

[原文](https://www.anthropic.com/research/formal-verification)
