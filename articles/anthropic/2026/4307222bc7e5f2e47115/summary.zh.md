---
article_id: 4307222bc7e5f2e47115
source_content_hash: 011bbfff95c2d3f74f5e629979fc91c2cabd4b237a807d175f56c2e511bc18f5
generated_at: '2026-11-16T06:31:17+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 011bbfff95c2d3f74f5e
source_anchor: We did not deliberately train Sonnet 5 on cybersecurity tasks
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T06:31:17+00:00'
  source_content_hash: 011bbfff95c2d3f74f5e629979fc91c2cabd4b237a807d175f56c2e511bc18f5
  reading_scope: full_text
---

# Claude Sonnet 5 发布：面向代理场景的 Sonnet 级新模型

博客介绍 Claude Sonnet 5，定位为最具代理能力的 Sonnet 模型，可制定计划、使用浏览器和终端等工具并自主运行，性能接近 Opus 4.8 但价格更低。官方报告称其相比前代 Sonnet 4.6 在推理、工具使用、编码与知识工作上明显提升，在代理安全评测中拒绝恶意请求和抵御提示注入劫持能力更好，幻觉与谄媚率更低；行为审计中错位行为率低于 Sonnet 4.6 但高于 Opus 4.8 和 Claude Mythos Preview。模型未针对网络安全任务进行刻意训练，在开发漏洞利用等危险网络技能评测上表现明显弱于 Opus 4.8 和 Mythos 5，且默认启用实时网络安全防护。发布时定价为每百万输入 tokens 2 美元、输出 10 美元，2026 年 8 月 10 日更新确认此定价永久生效。

**阅读价值：**帮助开发者了解 Sonnet 5 相对 Sonnet 4.6 与 Opus 4.8 的能力、安全评测结果、定价与各计划可用范围，以及可通过 effort 级别在成本与性能间权衡的具体用法。

**证据与限制：**性能与安全结论来自 Anthropic 自报的评测结果和系统卡，基准分数随评测方法变化（博客曾因方法论问题修正过 BrowseComp 图表）；定价与功能表述反映博客发布时的情况。

[原文](https://www.anthropic.com/news/claude-sonnet-5)
