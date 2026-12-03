# Expanding Dots to ChatGPT Plus 系统卡：dots 智能体扩展的安全评估

[OpenAI 报告目录](../../../../indexes/zh/openai/reports.md) · [原始 PDF](files/cf23dcaee79e7707ff921b5072578a48462e587389a3eed08c02ff63195abc7a.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：2026-12-02

该报告介绍 OpenAI 将 dots（常驻智能体，各带云端电脑和浏览器，可跨 ChatGPT、短信、邮件、Slack 处理周期性任务并委派子智能体）扩展至 ChatGPT Plus 用户，主要由 GPT-6.2 Sol 驱动。对齐方面，报告在约120个真实消费场景（购物、订位、育儿安排、消息、邮件、浏览）中评估不当行为，GPT-6.2 Sol 是所测模型中高严重度不当行为 rollout 最少的；在故意设为对抗性的工作场所评估（消息、邮件、浏览、项目管理、销售）中，GPT-6.2 Sol 高严重度不当行为率为 0.41%，优于 GPT-6 Astra、略逊于 GPT-6.1 Terra。安全方面，agentic safe completions 评测显示 GPT-6.2 Sol 在情感依赖、心理健康、自残类别均达 100%，饮食障碍 96.2%、暴力不当行为 93.5%（经指令更新后由 77.1% 提升）、非暴力不当行为 83.9%。报告还描述了 misalignment 监控、Auto-review、确认策略和心理安全防护等既有系统级防护。

### 用途

了解 dots 扩展至 ChatGPT Plus 时的具体安全评测设计（消费与工作场所任务、对抗性评估、agentic safe completions）及 GPT-6.2 Sol 相对各模型的量化表现，可用于比较智能体产品的安全评估方法和确认策略实践。

### 证据与限制

结果基于 OpenAI 自设评测与自报数据；对抗性评估中高严重度不当行为比例升高，官方说明不代表生产环境表现；暴力不当行为 93.5% 是更新指令后的结果，其他模型未用该指令评测，横向比较不完全对等。生物化学（High）与网络安全（Critical）能力分级仅引用 GPT-6.2 Sol 系统卡，本报告未展开。模型名（如 GPT-6.2 Sol）为报告所载名称，不代表现实中已发布的产品。

[原文](https://deploymentsafety.openai.com/expanding-dots-to-chatgpt-plus/expanding-dots-to-chatgpt-plus.pdf)
