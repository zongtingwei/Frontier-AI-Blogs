# 逆向分析 Claude 对 CVE-2026-2796 的漏洞利用

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-03-06

文章逆向分析 Claude Opus 4.6 针对已修复的 Firefox 漏洞 CVE-2026-2796 生成的利用程序，解释 WebAssembly 边界类型检查缺失如何造成类型混淆。研究通过执行记录梳理模型从已有测试用例构建利用能力、最终在精简 JavaScript shell 中实现代码执行的过程。团队为探索成功可能性进行了约350次尝试，强调成果只在移除部分浏览器防护的测试环境中成立。

### 用途

为安全研究者理解模型漏洞利用能力的形成过程提供案例，也说明评估应区分发现漏洞、构建利用程序和突破完整浏览器防护。

### 证据与限制

该成果不是逃逸浏览器沙箱的完整利用链；测试提供了漏洞材料、验证器和不同提示，且大量尝试仅有少数成功，不能推断模型已能稳定攻击正常配置的浏览器。

[原文](https://www.anthropic.com/research/exploit)
