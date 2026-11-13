---
article_id: fa002821b90d7a82b8e2
source_content_hash: 6beff5dae739094cfdeae4b1fc2f2c2e73fabdd5282135eb82037ac820623313
generated_at: '2026-11-13T06:58:52+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: ce17abad8cc0cd
source_anchor: The same models are then used to evaluate those conversations using
  a mix of deterministic checks
validation: schema, Chinese text, exact source anchor, source version
---

# Parloa 构建客户愿意交谈的服务智能体

文章介绍 Parloa 如何利用 OpenAI 模型构建企业语音客服平台 AMP，让业务专家用自然语言定义角色、工具和边界，再通过模拟通话、规则检查与模型评分反复验证。运行时系统结合检索、后端工具调用、模块化子智能体和确定性步骤，并分别评估语音链路的延迟与质量。案例自报一家全球旅游企业请求人工客服的次数减少 80%，但未披露完整评估设计。

**阅读价值：**可供语音客服团队参考从上线前模拟到上线后评估的流程，以及灵活对话与关键步骤确定性控制的结合方式。

**证据与限制：**收益属于企业案例自报，缺少样本、基线与观察周期，人工请求减少不能直接等同于满意度提升；语音到语音模型当时仍在评估生产适用性。

[原文](https://openai.com/index/parloa)
