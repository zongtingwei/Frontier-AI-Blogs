---
article_id: f6a301346a05e615cdbc
source_content_hash: b78f70e3e1cd8ea7642735faa1e460d414fabb756624ac1aa0173509a7cdcc0e
generated_at: '2026-11-19T03:45:35+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: b78f70e3e1cd8ea76427
source_anchor: we proved security properties at the assembly code level (RISC-V) in
  over 100 real-world open-source software libraries
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T03:45:35+00:00'
  source_content_hash: b78f70e3e1cd8ea7642735faa1e460d414fabb756624ac1aa0173509a7cdcc0e
  reading_scope: full_text
---

# LLM 让大规模形式化软件验证可行：用 Claude 证明 123 个开源库的汇编级安全性质

博客介绍 Anthropic 与 Theorem 的合作：把 OSS-Fuzz 模糊测试自动转化为 RISC-V 二进制层面的规格，由 Claude 生成 Rocq 形式化证明。数周内 Claude 补丁修复所发现漏洞后，证明了 123 个开源库共 239 个入口点在 64 MB 以内任意输入下不会崩溃，证明约 1.8 亿行 Rocq。过程中发现了多年未测出的越界读写等漏洞，包括需约 20 MB 输入的下溢和 CVE-2026-56132 的再发现。

**阅读价值：**说明如何将既有模糊测试转为可证明的规格并自动生成证明，提供证明脚本、RISC-V/Linux 语义、Claude skill 与专家评审 PDF，开发者可复用或验证自己代码。博客还报告证明可跨程序复用（共享工作区省 17% token）及新模型 token 消耗下降的实测数据。

**证据与限制：**证明限定于单线程静态 RISC-V 二进制、musl libc、Linux OS 等假设；ASan 检测不到所有内存安全问题，且未覆盖所有入口点，调用方误用不在范围内。'无崩溃证明'不等于无漏洞：剩余错误可能在 Rocq 检查器、RISC-V/Linux 语义或规格本身中。其他案例（zlib 规格证明、Rust Python 解释器 99.95% 一致性、PDF 阅读器漏洞数量）为博客自报数据。

[原文](https://www.anthropic.com/research/formal-verification)
