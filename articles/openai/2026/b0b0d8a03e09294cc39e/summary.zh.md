---
article_id: b0b0d8a03e09294cc39e
source_content_hash: 970793517086aaa660ecda5f57a22d200732e7315af11e47e277aa12a02932d1
generated_at: '2026-12-03T01:52:36+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 970793517086aaa660ec
source_anchor: Mo ended up finding 4.6x as many labeled bugs as Claude Code’s best
  setup
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-03T01:52:36+00:00'
  source_content_hash: 970793517086aaa660ecda5f57a22d200732e7315af11e47e277aa12a02932d1
  reading_scope: full_text
---

# Momentic 客户案例：用 OpenAI 模型构建自维护软件测试与 AI QA 工程师

博客介绍 Momentic 基于 GPT-6.2 Sol 和 GPT-6 Luna 构建 AI 测试产品：自维护测试套件可在产品变更后自动更新测试，其 AI QA 工程师 Mo 可对 Web、移动和桌面应用做 bug bash 并复现 bug。据官方报告，2026 年 9 月至 11 月其测试了 120 万次提交，为客户运行超 360 万次测试；其公开基准 QA Bench 上，Mo 找到的已标注 bug 数为 Claude Code 最佳配置的 4.6 倍。

**阅读价值：**了解基于意图而非选择器的 AI 测试架构设计（AI Action、失败分类、自动修复等子代理分工），以及自建公开基准 QA Bench 的评测方法，可为软件测试自动化产品选型和 QA 流程改造提供参考。

**证据与限制：**数据为 Momentic 2026 年 9-11 月自报运营指标；QA Bench 结果仅覆盖四个开源应用、不给源码、限时对比，4.6 倍为该公司自报结果，未经独立验证。

[原文](https://openai.com/business/customer-stories/momentic)
