# 大语言模型让更大规模的软件形式化验证成为可能

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-10-22

文章介绍 Anthropic 与 Theorem 将现有模糊测试转成 RISC-V 二进制规格，由 Claude 编写证明并交给 Rocq 检查。官方报告，团队修复发现的问题后，为123个开源库的239个入口证明了限定条件下、输入小于64 MB时不会崩溃，并生成约1.8亿行证明；共享已有证明还降低了小规模实验中的 token 消耗。

### 用途

为复用测试入口定义安全性质、在二进制层面验证现有软件，以及通过证明失败定位漏洞提供可借鉴的方法。

### 证据与限制

证明依赖正确的规格、机器语义和检查器，并限定于固定内存预算下的单线程静态 RISC-V/Linux 程序；未覆盖全部入口或所有内存错误，不能推出整个库无缺陷或实际部署均安全。

[原文](https://www.anthropic.com/research/formal-verification)
