---
article_id: ea92da5c121ecb452702
source_content_hash: a2a70bc96266a57953229b8e169c1f89b0d017583a07ad11434e23d7d8fc1b0e
generated_at: '2026-11-13T06:20:06+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: bbf2a3405ed436
source_anchor: The orchestrator doesn’t directly decide which ad will be served, nor
  does it set a price.
validation: schema, Chinese text, exact source anchor, source version
---

# 我们如何构建兼顾用户信任与相关性的 ChatGPT 新型广告系统

文章介绍以有状态会话和后训练大模型为核心的广告架构，通过持续更新上下文理解用户意图，由模型调用检索、筛选、评分和竞价工具。广告服务与回答生成采用独立模型及代码，允许不展示广告，也不等待广告而延迟回答；最终选择和定价由竞价工具完成。官方还介绍了结合日志、模型评估与用户反馈的改进机制，并报告上线不足200天达到10亿美元年化收入运行率。

**阅读价值：**为对话式广告系统提供具体架构参考，尤其适合研究意图随多轮对话变化、广告与回答隔离，以及候选检索到实际曝光的分阶段监控。

**证据与限制：**架构效果和收入均为官方自述，未提供独立审计或相关性对照实验；年化收入运行率不等于已实现全年收入，设计上的隔离也不能单独证明用户信任得到保障。

[原文](https://openai.com/index/building-chatgpt-ad-stack)
