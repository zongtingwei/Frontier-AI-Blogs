# Anthropic 评估大模型加速 N-day 漏洞利用开发的能力

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-06-08

Anthropic 测试大模型能否基于公开补丁快速开发 N-day 漏洞利用。在 18 个 Firefox SpiderMonkey 安全补丁上，Claude Mythos Preview 自主构建了 8 个可用的代码执行漏洞利用，首个 PoC 约 12 分钟出现；在 21 个 Windows 内核本地提权漏洞上（仅有二进制文件），它产出 18 个 PoC 和 8 条从低权限用户到 SYSTEM 的完整提权链，平均每条提权约 2000 美元 API 费用。博客指出补丁武器化已从过去的数周缩短到数小时，建议防御方加快补丁部署速度。

### 用途

可用于理解 LLM 对补丁间隙（patch gap）威胁的量化评估方法，包括 Firefox jsshell 与 Windows 内核两套评测框架、PoC 与完整利用链的判定标准，以及 memory-safe 语言、Control Flow Guard 等供应链侧缓解建议。

### 证据与限制

结果来自 Anthropic 自建评测环境（jsshell 与受控虚拟机，无网络访问，验证方式为崩溃和 whoami 提权），仅覆盖特定补丁样本；博客明确指出将利用转化为真实攻击行动仍需目标发现、投递和免杀等额外工作。Firefox 漏洞仅选取修复公开至少 90 天的 bug；Windows 漏洞均为本地提权类，其评测未涉及远程利用场景。

[原文](https://www.anthropic.com/research/n-days)
