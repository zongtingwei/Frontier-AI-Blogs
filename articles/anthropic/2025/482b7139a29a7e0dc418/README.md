# Anthropic 介绍面向网络防御者的 Claude Sonnet 4.5 网络安全能力改进

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-09-29

博客介绍 Anthropic 为提升 Claude 的防御性网络安全能力所做的专项研究，包括代码漏洞发现、修补和在模拟环境中测试弱点，但刻意避开高级漏洞利用和恶意软件编写等进攻性增强。在 Cybench 上，Sonnet 4.5 单次尝试成功率超过 Opus 4.1 十次尝试的成绩，10 次尝试成功率达 76.5%，较六个月前 Sonnet 3.7 的 35.9% 翻倍；在 CyberGym 上，按公开榜单每漏洞 2 美元成本约束取得 28.9% 的当时最佳成绩，放开限制后 30 次尝试可复现 66.7% 程序中的漏洞并发现超过 33% 项目的新漏洞。博客还引用 HackerOne 和 CrowdStrike 的使用反馈，并主张现在是加快防御性 AI 应用的关键时刻。

### 用途

可用于了解 Sonnet 4.5 在漏洞发现基准上的具体成绩与提升幅度、多次尝试评估的重要性，以及 Anthropic 对防御性 AI 能力建设的方向（如补丁生成预研、SOC 自动化、SIEM 分析等建议方向）。

### 证据与限制

Cybench/CyberGym 为基准测试成绩，真实环境更复杂；补丁评估以 Claude 自评并与人工参考补丁比较，作者承认可能存在假阴性，仅 15% 被判语义等价，属初步研究；HackerOne 与 CrowdStrike 数据为企业自报，无独立验证；博客为厂商发布，属当时报告。

[原文](https://www.anthropic.com/research/building-ai-cyber-defenders)
