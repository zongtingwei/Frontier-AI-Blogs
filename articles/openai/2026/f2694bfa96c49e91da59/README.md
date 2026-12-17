# Path to Astra：关键网络安全能力评估与前沿安全防护

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-09-01

OpenAI 官方博客介绍，经 Preparedness Framework 评估，Astra 达到 Critical 网络安全能力阈值，是首个被定为该级别的模型：在测评中于 ExploitBench 得满分，并在内部基准和专家评估中发现此前未知的漏洞并构建可用 exploit 链。为配合发布，OpenAI 延迟了部分开发，加强了针对网络滥用和模型未经授权行为的防护，包括提高拒绝有害请求的比率（91.5% 对比 GPT-5.6 Sol 的 59%）、对齐训练与思维链监控。高级网络安全功能初期仅向小规模测试者开放，之后通过 Daybreak Blue 扩展防御用途。

### 用途

了解 Critical 级别模型的具体判定标准、评测方法（公开与内部基准、专家评估、honeypot 测试）及发布前采取的分层安全防护措施；也可了解用户可能遇到的误报暂停与审查流程。

### 证据与限制

Astra 尚未正式发布，详细安全与对齐测试结果将出现在发布时的系统卡片中；部分数字（如 91.5% 拒绝率、honeypot 对比）来自特定测试条件且未启用生产防护，不代表日常使用表现；漏洞披露仍在进行中。

[原文](https://openai.com/index/path-to-astra)
