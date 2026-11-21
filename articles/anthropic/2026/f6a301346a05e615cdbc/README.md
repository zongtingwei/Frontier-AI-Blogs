# LLM 使大规模形式化软件验证可行：Claude 对 123 个开源库完成汇编级安全证明

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-10-22

博客介绍 Anthropic 与 Theorem 合作的实验：将 Google OSS-Fuzz 中开源库的 fuzz 测试自动转为规格，用 Claude 在编译后的 RISC-V 指令层面书写 Rocq 形式化证明。几周内 Claude 在 123 个库的 239 个入口点上修复发现的漏洞并证明任意小于 64 MB 输入下不崩溃，证明共约 1.8 亿行 Rocq；过程中发现了模糊测试难以触发的越界读写等漏洞。博客还报告 zlib 规格验证、Rust Python 解释器（与 CPython 99.95% 行为一致）等案例，并指出证明可复用、新模型耗 token 更少可摊薄成本。

### 用途

读者可了解将现有测试套件转为形式化规格、在二进制层面验证真实软件的具体流程与限制条件，以及发布的证明、RISC-V 与 Linux 语义和 Claude skill 等资源，用于评估或复现 LLM 辅助的形式化验证工作流。

### 证据与限制

证明仅覆盖单线程静态 RISC-V 二进制（musl libc）在 Linux 下的特定安全属性，且基于固定的 RISC-V 与 Linux 进程形式模型、定理陈述和 Rocq 检查器等可信组件；“形式化验证通过”不等于无漏洞，规格与真实机器不符时仍可能存在缺陷，未验证所有入口点，ASan 也无法检测所有内存安全问题。token 成本高（数亿 token 级），效率改进数据来自 36 个小规模任务。

[原文](https://www.anthropic.com/research/formal-verification)
