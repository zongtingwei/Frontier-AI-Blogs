# Claude Opus 4.7 发布说明

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-04-16

博客介绍 Claude Opus 4.7 正式可用，相比 Opus 4.6 在复杂软件工程、指令遵循、高分辨率图像（长边最高 2,576 像素）和文件系统记忆方面有改进，并在 Finance Agent 与 GDPval-AA 评测上取得领先。模型定价与 4.6 相同（每百万输入 token 5 美元、输出 25 美元），但使用新 tokenizer，同一段输入可能多消耗约 1.0–1.35 倍 token，且高 effort 下输出更多。同时发布 xhigh effort 档位、API task budget 公测、Claude Code 的 /ultrareview 与 auto mode，并上线自动检测和拦截高风险网络安全用途的防护机制。

### 用途

升级或选型前可据此评估 token 成本变化与迁移要点；开发者可参考 effort 档位、task budgets 与迁移指南来调整提示和工具链；写死旧模型宽松解释方式的提示词需按“更字面化的指令遵循”重新调优。

### 证据与限制

评测结果、内部测试与早期用户反馈均为 Anthropic 自报，官方也建议用真实流量自行测量差异；网络安全能力对比 Mythos Preview 的表述为官方说明，博客未给出具体评测数字。

[原文](https://www.anthropic.com/news/claude-opus-4-7)
