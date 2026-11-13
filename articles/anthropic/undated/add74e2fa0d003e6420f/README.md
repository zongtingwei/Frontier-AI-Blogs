# Claude Sonnet 5.5 System Card：Anthropic 部署前安全评测与能力评估报告

[Anthropic 报告目录](../../../../indexes/zh/anthropic/reports.md) · [原始 PDF](files/89cfd6a6d3aa6148eaf23f4a53006950ee7746009f381237c62920c720725785.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：September 2026

报告介绍 Anthropic 于 2026 年 9 月 28 日发布的 Claude Sonnet 5.5 系统卡，覆盖七类部署前评测：RSP、网络（cyber）、安全防护与无害性、智能体安全、对齐评估、模型福祉及能力。模型训练数据截止可靠日期为 2026 年 6 月，输出仅文本。评测显示 Sonnet 5.5 在多数领域显著超越前代 Claude Sonnet 5，但通常不及 Claude Opus 5.5；RSP 结论是其未跨越 CB-2 或 Autonomy-2 阈值，错位风险被评为“低”。CB 自动化评测中 VCT 得分 0.58、Protocols 得分 0.67；CyScenarioBench 完成率 46.1%（Sonnet 5 为 0.7%）。在 Gray Swan 间接提示注入评测中，k=15 攻击成功率 3.4%，低于 Sonnet 5 的 6.7%；浏览器使用环境无防护配置下攻击成功率为 0%。能力评测上 SWE-Bench Pro 为 81.3%，HealthBench Professional 长度调整后 69.2%，GMMLU 42 种语言平均 92.1%。部署采用三阶段网络安全防护，被拦截请求回退至 Sonnet 5（API 需开发者选择加入）。

### 用途

用于了解 Sonnet 类模型部署前的系统化安全与能力评测方法、具体数值结果及部署防护策略；可作为编写模型系统卡、设计 CB/智能体安全评测和提示注入红队测试的参考。

### 证据与限制

全部结果来自 Anthropic 自报的部署前评测，多为模拟场景；行为审计为约 4,100 次调查会话的小规模内部测试，可能无法捕捉罕见行为；CB 评测为自动化代理评测而非湿实验验证；healthcare 分数为基准测试表现而非临床结果；外部基准（如 FrontierCode、DRACO）的评测设置与各发布方不完全一致，跨厂商数字不直接可比。

[原文](https://assets.claude.com/870c8f525702625d2c62fc6dd04c857e3250bec1.pdf)
