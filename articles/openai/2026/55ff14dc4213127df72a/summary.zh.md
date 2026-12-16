---
article_id: 55ff14dc4213127df72a
source_content_hash: f40debe00ba656113342f9e7072cc3e10156481d269ea92e66a893f019fad66f
generated_at: '2026-12-16T03:45:49+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f40debe00ba656113342
source_anchor: built a conversational video and cricket-stat discovery assistant into
  JioHotstar
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:45:49+00:00'
  source_content_hash: f40debe00ba656113342f9e7072cc3e10156481d269ea92e66a893f019fad66f
  reading_scope: full_text
---

# JioStar 首席架构师谈 5 亿用户规模的 AI 内容发现

OpenAI Executive Function 系列访谈，JioStar 首席架构师 Vijay Seshadri 介绍用 OpenAI API 在 JioHotstar 内构建语音-视觉对话助手，支持找影视、比赛片段和板球统计，覆盖 15 种语言、约八周上线，服务超 5 亿用户，最多 72.5 百万并发观赛。团队以准确率、延迟、成本三方权衡设计，采用 maker-checker 模式（LLM as judge 验证器）、先定护栏再建评测，并用领域专家构建种子数据集，Codex 用于加速生成评测用例。

**阅读价值：**为将 AI 应用从演示推向生产提供工程参考：如何划定系统不回答的范围、用反馈回路持续扩充评测、监控生产中的模型效果而非仅看 P99 延迟，以及高管应关注结果指标而非代码行数等输入指标。

**证据与限制：**内容为受访者自述经验与观点，属 Execut­ive Summit 访谈，无第三方验证；平台规模、用户占比（超 60% 用语音）等数字均为 JioStar 自报；经验基于其特定业务场景，未必适用于其他企业。

[原文](https://openai.com/index/jiostar-vijay-seshadri)
