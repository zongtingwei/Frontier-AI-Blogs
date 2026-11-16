# 面向网络防御者的 AI：Claude Sonnet 4.5 安全能力评测

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-09-29

博客介绍 Anthropic 为提升防御者能力，专门训练 Claude 在代码漏洞发现、修补和模拟安全基础设施测试方面的技能，使 Claude Sonnet 4.5 在网络安全任务上达到或超过两个月前发布的 Opus 4.1。评测显示：Cybench 上 10 次尝试成功率 76.5%（六个月前 Sonnet 3.7 为 35.9%）；CyberGym 上在每漏洞 2 美元成本约束下达 28.9% 的新纪录，放宽到 30 次尝试后可复现 66.7% 程序的漏洞，并在 33% 以上的项目中通过重复尝试发现新漏洞。博客还提及 DARPA AI Cyber Challenge、Safeguards 团队对滥用案例（如“vibe hacking”）的处置，并建议防御方尽快试验 AI 安全应用。

### 用途

提供 Claude 系列模型在 Cybench、CyberGym 等公开基准上的具体成功率和成本数据，可用于评估大模型在漏洞发现与修补任务上的实际水平；附带的补丁生成实验（15% 补丁被判与人类参考补丁语义等价）和 HackerOne、CrowdStrike 的合作反馈，可为安全团队设计 AI 辅助漏洞修复流程提供参考。

### 证据与限制

评测数据来自 Anthropic 自报及少量外部基准，Cybench 和 CyberGym 均为模拟或既有漏洞场景，不能等同于真实攻防环境；补丁质量由 Claude 自评且与参考补丁比较，存在假阴性限制；合作方引述为企业自报效率，未经独立验证；博客明确指出许多能力尚处早期、不及专业安全人员，模型当时未针对高级利用或恶意软件编写做增强。

[原文](https://www.anthropic.com/research/building-ai-cyber-defenders)
