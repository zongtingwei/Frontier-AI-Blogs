---
article_id: b4c703c52b1abe662f7f
source_content_hash: dd583ca60e4e1c6df21dde9db89a5648e846d46a45428f99278a0f8daf92c108
generated_at: '2026-11-13T07:03:11+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: ff59009b57d5b3
source_anchor: 'There''s no multiplier: a 900K-token request is billed at the same
  per-token rate as a 9K one.'
validation: schema, Chinese text, exact source anchor, source version
---

# Opus 4.6 与 Sonnet 4.6 百万上下文正式开放

文章宣布 Opus 4.6 与 Sonnet 4.6 的百万 token 上下文正式开放，整个窗口采用标准单价，无长上下文附加费，单次请求的图像或 PDF 页数上限增至600。文中说明当时超过20万 token 的请求不再需要测试版请求头，指定 Claude Code 套餐使用 Opus 4.6 可默认获得百万上下文。官方同时报告 Opus 4.6 的 MRCR v2 得分为78.3%，并列举代码审查、法律和科研场景反馈。

**阅读价值：**有助于评估大规模文档、代码差异和长任务轨迹能否放入同一窗口，以及扩展上下文对分块、压缩和费用设计的影响。

**证据与限制：**上下文容量与单项检索成绩不能保证任意长任务准确完成；客户对质量和压缩减少的反馈并非受控实验。套餐、渠道和价格均为文章当时信息。

[原文](https://claude.com/resources/articles/1m-context-ga)
