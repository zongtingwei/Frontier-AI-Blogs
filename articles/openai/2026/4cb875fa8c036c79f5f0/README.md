# Intuit 与 OpenAI 联合构建 NightFalcon AI 安审系统

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-03

博客介绍 Intuit 与 OpenAI 合作构建的 NightFalcon，一个基于 OpenAI 模型（通过 Daybreak Red 与 Daybreak Blue 提供）的 AI 安全审查系统。系统先以代码图映射应用的服务、数据与工作流，再由智能体排查授权缺口、过度权限和缺失认证等业务逻辑漏洞，高严重度发现还经对抗性审查复核。Intuit 自报 87% 的发现为确认并已修复的漏洞，最常见为授权缺口（约3/10）与过度权限（近2/10），系统已开源。

### 用途

安全团队可参考其工作流审查方法：代码图映射、智能体调查、对抗性证据复核与带复现步骤的报告生成；已开源，可复用其思路或参与贡献，适用于发布前及演进中的跨服务业务流程安全审查。

### 证据与限制

87% 等数字为 Intuit 自报数据，非第三方评测；报告未提供基线对比、误报率细节或外部部署效果，效果可能依赖 Intuit 自身的业务上下文与配置。

[原文](https://openai.com/business/customer-stories/intuit)
