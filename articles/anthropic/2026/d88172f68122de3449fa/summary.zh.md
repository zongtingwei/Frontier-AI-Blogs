---
article_id: d88172f68122de3449fa
source_content_hash: da0ec623180f243730a991c9a98e66350153a65dc20d67d2cefbb36083ab05e5
generated_at: '2026-12-04T12:15:59+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: da0ec623180f243730a9
source_anchor: It generates output up to 30% faster than Fable 5.1 and costs less
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:15:59+00:00'
  source_content_hash: da0ec623180f243730a991c9a98e66350153a65dc20d67d2cefbb36083ab05e5
  reading_scope: full_text
---

# Claude Fable 5.2 与 Claude Mythos 5.2 发布说明

博客将 Claude Fable 5.2 定位为处理持续数小时的软件迁移等复杂、开放式技术工作，官方称其输出速度比 Fable 5.1 最快提升 30%，每百万输入和输出 token 的价格分别由 10 和 50 美元降至 8 和 40 美元；多数编程和知识工作建议先用 Claude Opus 5.5，任务超出其能力时再升级。用户可通过模型选择器、Claude Code 2.1.321 或更高版本中的 `/model fable`，或 API 标识 `claude-fable-5-2` 调用；其上下文窗口为 1M token、最大输出为 128K token，当时列出的平台包括 Claude API、Claude Platform on AWS、Amazon Bedrock、Google Cloud 和 Microsoft Foundry。Claude Mythos 5.2 是面向 Cyber 和 Life Sciences Verification Programs 组织的同一模型，Claude Security 当时也改用其扫描；Fable 5.2 的 computer use 需切换到 `computer_toolset_20260801`，Amazon Bedrock 除外，advisor 工具的 advisor 则必须是 Fable 5.2 或 Mythos 5.2。

**阅读价值：**为模型选型、成本核算和平台接入提供明确的版本、价格、上下文及输出上限，并列出 computer use 与 advisor 工具迁移时的兼容要求。

**证据与限制：**30% 是官方给出的相对 Fable 5.1 的最高输出提速，不代表所有任务都能达到，也不是质量评测结论。Mythos 5.2 仅限相关验证计划组织，工具使用还有特定工具集和 advisor 模型限制。

[原文](https://claude.com/changelog/claude-fable-5-2-and-mythos-5-2)
