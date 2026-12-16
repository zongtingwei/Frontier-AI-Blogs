---
article_id: 742d30efdc4090c11a97
source_content_hash: 1cf30812dfc863a507a954355f6da1044fbf210a90a7d6ae60046134a49c2150
generated_at: '2026-12-16T03:45:58+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 1cf30812dfc863a507a9
source_anchor: investigations into security issues used to take an hour or two
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:45:57+00:00'
  source_content_hash: 1cf30812dfc863a507a954355f6da1044fbf210a90a7d6ae60046134a49c2150
  reading_scope: full_text
---

# OpenAI 介绍用 Codex Ultrafast 将事故调查从数小时缩短到数分钟

博客介绍 OpenAI 内部将 Codex 的高速模式 Ultrafast 用于事故响应：工程师让 Codex 同时监控和调查多个潜在原因，从日志、Slack 等数据源获取答案。数据显示中心安全架构师 AJ Trbojevic 表示安全调查过去需一到两小时，现在约 10 到 15 分钟，有时接近实时；Jeff Niu 称多数查询响应低于 30 秒。文中还提到 Ultrafast 让工程师更愿意做大型重构，并可用常驻 Codex 线程做每日日程和消息提醒。

**阅读价值：**了解 OpenAI 内部如何将高速 AI 代理用于事故响应、安全调查和日常辅助的具体工作流示例，可为设计低延迟 AI 协作流程提供参考。

**证据与限制：**为 OpenAI 自报的内部使用案例和员工个人感受，效率数据来自官方博客，无第三方验证；具体模型、指标口径和适用环境未详述。

[原文](https://openai.com/index/openai-cut-incident-investigation)
