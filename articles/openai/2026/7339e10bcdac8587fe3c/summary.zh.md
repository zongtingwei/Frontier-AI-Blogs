---
article_id: 7339e10bcdac8587fe3c
source_content_hash: 0613155a552615374abf54662261f6fea94b38f783e70152a792c68ab5bdd98e
generated_at: '2026-12-31T05:26:31+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 0613155a552615374abf
source_anchor: memory recall misses dropped by 30% (based on in-product frustration
  signals), and next-day user retention rose more than 20%
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-31T05:26:30+00:00'
  source_content_hash: 0613155a552615374abf54662261f6fea94b38f783e70152a792c68ab5bdd98e
  reading_scope: full_text
---

# Tolan 基于 GPT-5.1 构建语音优先 AI 伴聊应用

博客介绍 Portola 团队的语音 AI 应用 Tolan，用户与个性化动画角色进行开放式语音对话。为应对语音对话的即时性与话题突变，Tolan 每轮从零重建上下文窗口，纳入消息摘要、角色卡、向量检索记忆与语气信号；记忆用 text-embedding-3-large 嵌入并存入 Turbopuffer，实现低于 50ms 的检索，并每晚压缩低价值记忆与消解矛盾。团队报告采用 GPT-5.1 后语音启动时间缩短超过 0.7 秒，基于产品内挫败信号的记忆召回失误下降 30%，上线 GPT-5.1 驱动角色后次日留存上升超过 20%。

**阅读价值：**展示了语音优先 agent 的具体架构做法：逐轮重建上下文、向量化记忆检索、夜间记忆压缩、动态人格与语气调控，可为构建低延迟、长对话一致性的语音 AI 产品提供参考。

**证据与限制：**文中效率与留存数据为该团队自报，记忆召回失误下降基于产品内挫败信号而非独立评测；发布时间、评分和用户规模等均为博客当时报道，后续情况可能变化。

[原文](https://openai.com/index/tolan)
