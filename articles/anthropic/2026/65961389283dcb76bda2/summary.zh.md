---
article_id: 65961389283dcb76bda2
source_content_hash: f5e3bf7c046b5c29fec2e0a225b7432e08fcd68748894f1ab17b3f4cccc93a00
generated_at: '2026-11-13T06:46:47+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 2c3afa6b2a15ca
source_anchor: When Claude Fable 5 ran the eval, the model achieved 72.9% at Max effort
validation: schema, Chinese text, exact source anchor, source version
---

# Cursor 如何评估 Claude Fable 5 处理最棘手工程问题的能力

文章介绍 Cursor 用自建 CursorBench 测试含糊提示、错误问题定位等真实工程情境，报告 Claude Fable 5 在 Max effort 设置下得分 72.9%。工程师 Nate Schmidt 结合个人工作流和航天模拟器试验，认为模型更能围绕整体目标规划、收集反馈并调整方案。团队据此把它用于难题和重构，同时让较轻模型承担常规工作。

**阅读价值：**为设计贴近实际开发的评测提供参考：同时检查意图理解、根因定位、修复验证，以及解决难题所需的时间和操作量。

**证据与限制：**基准结果限于 CursorBench 及指定设置，个人模拟器试验不是受控比较；标题的“最难 1%”不代表统计覆盖，连续数日至数周无人值守仍是计划中的实验。

[原文](https://claude.com/resources/articles/working-at-the-frontier-cursor)
