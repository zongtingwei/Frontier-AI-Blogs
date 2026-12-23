---
article_id: 9eb53f07b39bb8fc0a4d
source_content_hash: 0bcd565f6319f0ca6dd53552923a58400871abc86e6362298356f3f9b8a18d1f
generated_at: '2026-12-23T01:39:00+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 0bcd565f6319f0ca6dd5
source_anchor: It can read drawings and screenshots more reliably, it's much better
  at anything visual
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:38:59+00:00'
  source_content_hash: 0bcd565f6319f0ca6dd53552923a58400871abc86e6362298356f3f9b8a18d1f
  reading_scope: full_text
---

# Opus 5.6 使用指南：大型任务、视觉输入与运行时间控制

博客介绍 Opus 5.6 相比 Opus 5.5 在读图纸截图、3D/动画/游戏、鼠标精确操作上更可靠，并给出五条使用建议：交出完整任务并附自检方式、直接给图而非文字描述、预留跟进消息、明确测试量、Pro 用户先试简单任务。文中用棋类引擎、建筑维修图纸报价、电路板改版、144 块拼图等任务对比两模型表现，并说明 Opus 5.6 自检更多导致部分任务耗时更长，可用 CLAUDE.md 规则或设定目标时长控制。

**阅读价值：**可按文中五条建议调整提示词写法，参考 CLAUDE.md 示例限制测试次数，并按博客给出的任务-模型选择表决定用 Opus 5.6、Sonnet 5.6 还是 Fable 5.2；自建 harness 者可参考 API 设置要点。

**证据与限制：**所有对比为官方在特定提示词与限时条件下的自报测试结果（多数为 5 次运行），不代表所有任务；Opus 5.6 不直接生成图像视频，只生成渲染代码；部分基准（如电路板中孔改动）官方承认可能对 Opus 5.5 不公平；Team/Enterprise 上 computer use 处于 beta 且需 owner 开启。

[原文](https://claude.dev/blog/getting-the-most-out-of-opus-5-6)
