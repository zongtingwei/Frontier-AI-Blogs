# Anthropic与Theorem用Claude对123个开源库做汇编级形式化验证

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-10-22

博客介绍Anthropic与Theorem合作，将OSS-Fuzz的模糊测试自动转为规格，用Claude在RISC-V二进制层面为123个开源库的239个入口点证明了任意64MB以下输入无崩溃，产出约1.8亿行Rocq证明，并修复过程中发现的数百个bug，包括一个约20MB特定输入才触发的越界写和CVE-2026-56132的复现。其他案例包括用自建x86语义证明Linux内核zlib符合RFC 1950，以及用Verus验证Rust版Python解释器，170万个随机程序中99.95%与CPython行为一致。博客还报告共享工作区使代理token消耗降低17%，Opus 5.5比Opus 5少约40% token完成半数36个验证任务。

### 用途

开发者可参考“模糊测试转规格”的验证流程，复用公开的Rocq证明、RISC-V与Linux语义及Claude skill来验证自己的代码；安全团队可了解在二进制层面做内存安全证明的可行路径与信任组件边界。

### 证据与限制

证明仅覆盖单线程静态RISC-V二进制、musl libc、64MB以下输入及已验证入口点，不等于无bug；Rocq、ISA与OS语义等信任组件仍可能有错；ASan不能检测全部内存安全问题，调用方误用库导致的破坏不在证明范围内；token成本高，zlib等案例仅涉及少数库且发现的corner case bug尚未全部上游修复。

[原文](https://www.anthropic.com/research/formal-verification)
