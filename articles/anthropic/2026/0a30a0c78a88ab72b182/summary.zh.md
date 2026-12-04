---
article_id: 0a30a0c78a88ab72b182
source_content_hash: bf0b8403c2202c3918df044f9ebbc3bbf65c0dc8578bfa0763c86686622cb292
generated_at: '2026-12-04T12:17:23+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: bf0b8403c2202c3918df
source_anchor: Claude Code can now write an orchestration script and run
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:23+00:00'
  source_content_hash: bf0b8403c2202c3918df044f9ebbc3bbf65c0dc8578bfa0763c86686622cb292
  reading_scope: full_text
---

# Claude Code 动态工作流可运行数百个子代理

博客介绍，面向全服务缺陷排查或涉及数百个文件的迁移等大任务，Claude Code 当时可编写编排脚本，在单次会话中并行运行数十至数百个子代理，并在结果交付用户前进行检查。用户可要求 Claude 创建工作流或开启 ultracode 设置；动态工作流当时在 Max、Team 和 Enterprise 计划中以研究预览形式提供。

**阅读价值：**可用于把跨服务排查和大规模代码迁移拆分为并行子任务，并由工作流统一编排和检查结果。

**证据与限制：**属于研究预览；博客未给出准确率、耗时、成本或与单代理方案对比的验证数据。

[原文](https://claude.com/changelog/claude-code-dynamic-workflows)
