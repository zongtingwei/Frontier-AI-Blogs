---
article_id: dd954fe97ea9426708a1
source_content_hash: 3fb7d6a7e70b75d9eef9c28eedbc5b005f9108441e2228685a86980614a65984
generated_at: '2026-12-18T01:57:16+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 3fb7d6a7e70b75d9eef9
source_anchor: the labelers preferred sentences copied wholesale from the input
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T01:57:16+00:00'
  source_content_hash: 3fb7d6a7e70b75d9eef9c28eedbc5b005f9108441e2228685a86980614a65984
  reading_scope: full_text
---

# 用人类偏好微调 GPT-2：风格续写与摘要实验

博客介绍当时 OpenAI 用人类偏好对 774M 参数的 GPT-2 做强化学习微调，任务包括基于 BookCorpus 的正面情感与 physically descriptive 语言续写，以及 TL;DR 和 CNN/Daily Mail 摘要。风格续写任务用 5000 个人类四选一比较样本即被标注者偏好，相对 base GPT-2 零样本模型在情感和描述性上分别达 88% 和 86%；摘要任务用 60000 次比较并需在线数据收集，模型学到整体复制原文句子但跳过无关开场白的“智能复制”行为，复制策略在输入以无信息开场白开头时大幅下降。作者总结标注者偏好与作者想学的质量标准存在错配：复制最容易保证准确但降低了句子新颖性，联合监督微调与人类微调时 ROUGE 上超过 lead-3 基线。博客还记录在线数据收集的软件复杂度、低延迟质量控制和奖励符号翻转 bug 等教训，并计划改用分批数据收集。

**阅读价值：**可用于了解用人类反馈微调大语言模型的早期工程实践：风格任务约 5k 标注即可见效而摘要需 60k 并依赖在线收集；复制行为与标注者启发式偏差的分析对设计标注指令和评测标准有参考价值；分批数据收集、降低任务歧义、类似 Andon cord 的训练中止机制等教训可用于规划 RLHF 项目流程。

**证据与限制：**结果基于当时的 GPT-2 与外部标注者（Scale）评估：风格续写的 88%/86% 偏好率来自用于训练的同一批标注者；摘要模型被作者评为“智能复制引擎”，其偏好超过人工参考摘要被作者认为是标注者启发式导致的错配；准确性数据为作者在每数据集 30 篇文章上人工判断，句子新颖性和复制起点统计来自博客自报，不代表后续或通用模型的表现。

[原文](https://openai.com/index/fine-tuning-gpt-2)
