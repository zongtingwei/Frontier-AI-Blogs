---
article_id: a6c92f94a0af49f7360a
source_content_hash: 7a4d39db24bd84e9eaf75326355303dfec71b403020814a7eb4ae382aa3f7a72
generated_at: '2026-12-13T12:37:53+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 7a4d39db24bd84e9eaf7
source_anchor: our most intelligent model to date and the first hybrid reasoning model
  on the market
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:37:53+00:00'
  source_content_hash: 7a4d39db24bd84e9eaf75326355303dfec71b403020814a7eb4ae382aa3f7a72
  reading_scope: full_text
---

# Claude 3.7 Sonnet 发布与 Claude Code 预览介绍

博客介绍 Claude 3.7 Sonnet 为当时首个混合推理模型，可在标准模式与扩展思考模式间切换，API 用户可用最高 128K 输出 token 的思考预算控制思考时长，定价为每百万输入 token 3 美元、输出 15 美元。官方报告其在 SWE-bench Verified 上以极简脚手架取得 63.7%（489 任务子集），高计算量脚手架下达 70.3%，并同步推出有限研究预览的命令行智能体编程工具 Claude Code。安全方面称相较前代减少 45% 的不必要拒绝。

**阅读价值：**可了解该模型的混合推理设计、思考预算控制方式、定价与各平台可用范围，以及 SWE-bench 与 TAU-bench 评测脚手架细节和未通过基础设施的 11 个测试用例清单，便于复现或对比评测设置。

**证据与限制：**性能数据与客户评价均为 Anthropic 自报或早期测试反馈，SWE-bench 高分依赖并行采样与评分模型等额外计算；Claude Code 当时为有限研究预览，功能描述仅代表发布时状态。

[原文](https://www.anthropic.com/news/claude-3-7-sonnet)
