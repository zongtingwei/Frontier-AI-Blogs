---
article_id: 9bf93d58cc35db9987f8
source_content_hash: aadf358a6245e85603e4d03905f2a02b6135b873d5d8c1910da70665a0db93c5
generated_at: '2026-12-18T01:55:38+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: aadf358a6245e85603e4
source_anchor: averaged $0.47 in estimated model costs and about four minutes per
  run
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T01:55:38+00:00'
  source_content_hash: aadf358a6245e85603e4d03905f2a02b6135b873d5d8c1910da70665a0db93c5
  reading_scope: full_text
---

# Asana 用 GPT-6 Astra 优化浏览器 agent，测试中成本降低 76 倍

Asana 的 StackAI CTO Frank Hidalgo 用 Codex 中的 GPT-6 Astra 调查并优化其浏览器 agent 工作流，在 144 次运行的测试中比较 GPT-6.1 Sol 与三个其他前沿模型。优化措施包括将缓存扩展到浏览历史、扩大历史文本保留量至 48 万字符、按批（积累到 20 张后只留最近一张）而非逐步删除截图。优化后的 GPT-6.1 Sol 工作流平均估计模型成本为每次 0.47 美元、约 4 分钟完成，比原生产环境 Model B（至少 36.21 美元、约 22.5 分钟）便宜 76 倍、快 5 倍；全部运行都完成任务且答案正确。

**阅读价值：**了解如何通过缓存历史、调整截图删除策略和扩大历史预算降低浏览器 agent 的推理成本并提升成功率：GPT-6.1 Sol 在更大历史预算下产出具正确答案的运行从 18 次中 3 次提高到全部 18 次。文中还展示用 AI agent 并行重构代码、跑实验并通过 Command 平台记录审查的流程，可作团队开展类似模型与工作流对比测试的参考。

**证据与限制：**成本与速度为估计值和均值（各配置 3 次运行），基线含达到步数上限的未完成运行，其均值仅为下界；测试为单一任务（从公开演示目录为 32 本书各收集 6 个字段），结果基于当时测试环境，不代表所有工作负载。研究由企业自报，完整研究发布于 Asana 与 StackAI 博客，此为官方博客报告。

[原文](https://openai.com/index/asana-browser-agent)
