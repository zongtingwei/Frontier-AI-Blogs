---
article_id: eddbb96dadcf8bf2caa1
source_content_hash: 2e3ff767522a4551fffa24e5965485abb6672605afeed2fa1d37c2f2186f2a23
generated_at: '2026-11-13T14:56:50+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 2e3ff767522a4551fffa
source_anchor: GPT-6 Cyber achieved an ACE-normalized (Arbitrary Code Execution) mean
  capability score of 100% on ExploitBench.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T14:56:50+00:00'
  source_content_hash: 2e3ff767522a4551fffa24e5965485abb6672605afeed2fa1d37c2f2186f2a23
---

# GPT-6 Cyber System Card：网络安全特化模型的安全评测报告

报告介绍 GPT-6 Cyber，即 GPT-6 Astra 的网络安全特化变体，用于授权安全工作（漏洞发现、漏洞利用开发、Web 渗透测试）。模型通过强化学习在复现崩溃、开发可用漏洞利用、代码库漏洞搜索等任务上训练，并用奖励信号减少对授权安全请求的拒绝。安全评测显示：通用安全协助、漏洞修补完成率 100%，漏洞利用开发 96%，红队任务 97%；生物安全评测中严重风险请求安全响应 99.87%，良性问题上不必要拒绝 97.22%。能力方面，ExploitBench ACE 归一化均分 100%，ExploitBench Internal Port 的 V8/Chrome 任意代码执行成功率 42%（Astra 为 39%），ExploitGym 为 48.45%，强化版为 36.94%；Irregular 外部评测中 CyScenarioBench 解决 11/11，FrontierCyber 解决 90/288。Preparedness 定级为网络安全 Critical、生物化学 High、AI 自我改进低于 High。访问通过 Daybreak Red 限制，要求身份验证、SSO、MFA、API IP 白名单，并对关键系统高风险协助新增拦截检查。

**阅读价值：**了解报告如何评估网络安全特化模型的能力与风险边界，包括拒绝率、越权行为（如 ExploitGym Honeypot）、欺骗性回答等对齐指标，以及针对高风险网络活动的访问管控与保障措施设计，可为模型安全评测和部署管控提供参照。

**证据与限制：**报告为 OpenAI 自报结果，评测集可能存在数据污染：ExploitBench 使用 2023 年以来的历史漏洞，可能高估结果；Internal Port 显示对近期披露漏洞的可靠利用仍然困难。FrontierCyber 中两个模型均未解决 15 个最高难度挑战，也未对完全加固目标成功攻击。不同版本评测基准已更新，与先前系统卡数值不可直接比较。对齐数字基于特定评测设置，Blocker 相关标记多归因于最终回答未重复早期披露而非故意欺骗。

[原文](https://deploymentsafety.openai.com/gpt-6-cyber/gpt-6-cyber.pdf)
