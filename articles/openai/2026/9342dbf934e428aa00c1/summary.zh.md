---
article_id: 9342dbf934e428aa00c1
source_content_hash: 8d004c92cfea886fcedd74b5cefe27342521f00001638f905f96e54b1138599f
generated_at: '2026-11-20T00:36:46+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 8d004c92cfea886fcedd
source_anchor: tracked more than 1,700 investigations and root caused over 600 cases
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-20T00:36:46+00:00'
  source_content_hash: 8d004c92cfea886fcedd74b5cefe27342521f00001638f905f96e54b1138599f
  reading_scope: full_text
---

# OpenAI 介绍用 Codex 驱动的 Performance Factory 自动排查 ChatGPT 性能回退

博客介绍 OpenAI 内部的 Performance Factory：一个在云端运行、用 Codex 智能体自动排查和修复性能回退的系统。其首个 Regression Workflow 在性能告警触发时自动开任务、由智能体定位根因、提出修复 PR，并在部署后验证是否恢复基线；官方称上线三个多月追踪超过1700次调查、根因确认超过600例。系统由任务跟踪器、派发循环、云端 Codex API 和事件订阅四部分组成，并用对抗性审查会话复核诊断和修复方案。

**阅读价值：**可了解用智能体工作流自动化性能工程的分阶段演进路径（从手动工具到技能封装再到端到端自动化）、工作流编排设计和基于历史事故的回测评估方法，对搭建类似智能体运维流程有直接参考价值。

**证据与限制：**数据（1700次调查、600例根因、70%根因准确率）来自 OpenAI 官方自报，未经独立验证；修复仍需工程师审核合并，智能体修复质量、根因准确性等指标仅为早期阶段结果，不代表通用场景效果。

[原文](https://openai.com/index/how-openai-performance-factory-keeps-chatgpt-fast)
