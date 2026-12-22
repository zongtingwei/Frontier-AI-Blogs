---
article_id: f6a301346a05e615cdbc
source_content_hash: 636ff350641cd03ffb155912cf333564a6417c9082dc57e4dfc92c15af8ecc5b
generated_at: '2026-12-22T05:57:29+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 636ff350641cd03ffb15
source_anchor: Using Claude, we proved security properties at the assembly
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T05:57:29+00:00'
  source_content_hash: 636ff350641cd03ffb155912cf333564a6417c9082dc57e4dfc92c15af8ecc5b
  reading_scope: full_text
---

# LLM 使大规模形式化软件验证成为可能：用 Claude 证明 123 个开源库的汇编级安全性质

Anthropic 与 Theorem 合作，把 OSS-Fuzz 的模糊测试自动转为“测试永不崩溃”的形式化规范，用 Claude 在编译后的 RISC-V 汇编层面写出 Rocq 证明。数周内 Claude 修补发现的漏洞后，证明了 123 个开源库、239 个入口点在小于 64 MB 的任意输入下不会崩溃（含 ASan 崩溃），证明约 1.8 亿行 Rocq 代码，单一证明典型约 60 万行。过程中发现了模糊测试难以触发的漏洞，如约 20 MB 特定布局输入下的下溢越界写、需 64 MB 输入和 2 GB 内存的越界读，以及 libexpat 的 CVE-2026-56132。

**阅读价值：**了解如何把现有模糊测试转化为可证明的规范、在二进制层直接验证 C/C++ 库而无需重写代码，以及信任组件（RISC-V/Linux 形式语义、Rocq 检查器）的具体边界；开发者可参考已公开的证明与 Claude skill 复用这套流程验证自己的代码。

**证据与限制：**证明仅适用于单线程静态链接 musl libc 的 RISC-V 二进制、Linux 系统，输入上限 64 MB；多数人实际在 x86/ARM 上动态链接 glibc 运行这些库。“形式化验证”不等于无 bug：剩余漏洞可能在规范、语义模型或 Rocq 检查器中，ASan 也检测不了全部内存安全问题，且未覆盖每库全部入口点和调用方误用情形。漏洞数量与修补结果为项目自报。

[原文](https://www.anthropic.com/research/formal-verification)
