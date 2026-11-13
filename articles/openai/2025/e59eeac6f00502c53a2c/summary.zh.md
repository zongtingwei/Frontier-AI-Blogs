---
article_id: e59eeac6f00502c53a2c
source_content_hash: c4a0f6dcdef1f2161037dd7e4d83e7ea2c55070164994aad412afaa315774a7c
generated_at: '2026-11-13T07:32:51+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 2d5464796db6dc
source_anchor: We evaluate model performance and find that frontier models are still
  unable to solve the majority of tasks.
validation: schema, Chinese text, exact source anchor, source version
---

# SWE-Lancer：以真实自由职业工程任务评估模型

文章推出 SWE-Lancer，收录超过1400项 Upwork 软件工程任务，对应真实报酬总额约100万美元，涵盖独立开发与技术方案选择。开发任务用经工程师三重核验的端到端测试评分，管理任务则对照原聘用经理的选择；官方发现前沿模型仍无法完成多数任务，并开放 Docker 镜像及 Diamond 评测集。后续更新移除了执行时的联网要求，以减少成绩波动。

**阅读价值：**将真实工程任务、测试结果和历史报酬联系起来，可用于研究模型的工程能力及潜在经济影响。

**证据与限制：**报酬映射不等于模型实际获得收入；管理任务以原经理选择为参照，且数据集版本和执行环境变化会影响成绩可比性。

[原文](https://openai.com/index/swe-lancer)
