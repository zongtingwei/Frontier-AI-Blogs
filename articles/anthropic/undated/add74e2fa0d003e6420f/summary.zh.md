---
article_id: add74e2fa0d003e6420f
source_content_hash: 8313b6dfca7ad5facdce8df7745cae8f2ad977f5c0d76915e5c3b26e9e4c5e60
generated_at: '2026-11-13T14:58:18+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 8313b6dfca7ad5facdce
source_anchor: it has the lowest propensity for unprompted boundary probing and unsanctioned
  third-party contact
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T14:58:18+00:00'
  source_content_hash: 8313b6dfca7ad5facdce8df7745cae8f2ad977f5c0d76915e5c3b26e9e4c5e60
---

# Claude Sonnet 5.5 System Card：Anthropic 部署前安全评测与能力评估报告

报告介绍 Anthropic 于 2026 年 9 月 28 日发布的 Claude Sonnet 5.5 系统卡，覆盖七类部署前评测：RSP、网络（cyber）、安全防护与无害性、智能体安全、对齐评估、模型福祉及能力。模型训练数据截止可靠日期为 2026 年 6 月，输出仅文本。评测显示 Sonnet 5.5 在多数领域显著超越前代 Claude Sonnet 5，但通常不及 Claude Opus 5.5；RSP 结论是其未跨越 CB-2 或 Autonomy-2 阈值，错位风险被评为“低”。CB 自动化评测中 VCT 得分 0.58、Protocols 得分 0.67；CyScenarioBench 完成率 46.1%（Sonnet 5 为 0.7%）。在 Gray Swan 间接提示注入评测中，k=15 攻击成功率 3.4%，低于 Sonnet 5 的 6.7%；浏览器使用环境无防护配置下攻击成功率为 0%。能力评测上 SWE-Bench Pro 为 81.3%，HealthBench Professional 长度调整后 69.2%，GMMLU 42 种语言平均 92.1%。部署采用三阶段网络安全防护，被拦截请求回退至 Sonnet 5（API 需开发者选择加入）。

**阅读价值：**用于了解 Sonnet 类模型部署前的系统化安全与能力评测方法、具体数值结果及部署防护策略；可作为编写模型系统卡、设计 CB/智能体安全评测和提示注入红队测试的参考。

**证据与限制：**全部结果来自 Anthropic 自报的部署前评测，多为模拟场景；行为审计为约 4,100 次调查会话的小规模内部测试，可能无法捕捉罕见行为；CB 评测为自动化代理评测而非湿实验验证；healthcare 分数为基准测试表现而非临床结果；外部基准（如 FrontierCode、DRACO）的评测设置与各发布方不完全一致，跨厂商数字不直接可比。

[原文](https://assets.claude.com/870c8f525702625d2c62fc6dd04c857e3250bec1.pdf)
