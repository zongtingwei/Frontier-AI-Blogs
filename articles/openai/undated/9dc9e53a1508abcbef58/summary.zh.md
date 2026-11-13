---
article_id: 9dc9e53a1508abcbef58
source_content_hash: bc60c88bee696c020d2e1c72b901f1317167abaeec99401a146367aebbd0dad0
generated_at: '2026-11-13T15:09:58+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: bc60c88bee696c020d2e
source_anchor: a benchmark of 1,215 realistic mental health conversations aimed at
  evaluating
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:09:58+00:00'
  source_content_hash: bc60c88bee696c020d2e1c72b901f1317167abaeec99401a146367aebbd0dad0
---

# MentalHealthBench：由专家参与构建的真实心理健康对话评测基准报告

报告介绍 OpenAI 发布的 MentalHealthBench：一个包含 1,215 段合成心理健康对话的评测基准，对话基于隐私保护分析（类似 Clio）提取的真实 ChatGPT 使用模式，由 LLM 用户模拟器生成。每段对话由超过 80 名来自 20 多个国家、掌握 19 种语言的精神科医生和心理专家撰写评分量纲：两名专家独立撰写、第三人裁决，正向/负向标准权重在 -10 到 10 之间，并归入 10 个行为轴（如情境询问、紧急度校准、现实检验、共情支持等）。评测采用 LLM 评审（GPT-5.6 Sol 高推理强度），每模型采样 4 个回答，主要报告任务截断分。数据覆盖非急性（53.5%）、高敏锐度（18.2%）和急症（28.3%）三类，用户画像含成人（68.1%）、青少年（21.2%）、临床医生（5.8%）和照护者（4.9%）。结果显示模型总体稳步进步（GPT-6 Astra 得 57.3% 居首），但在寻求适当情境和紧急度校准上仍有差距；专家量纲与真实用户量纲在非急性任务上仅 25.7% 权重对齐，直接矛盾仅 1.0%，用户反馈是补充信号但不能替代临床与安全指导。报告还比较了专家撰写回答（38.5%，偏短且少罚分）与面向量纲优化的回答（99.0%）。

**阅读价值：**可用于了解心理健康对话评测的构建方法（多人裁决的量纲设计、行为轴分解、LLM 评审协议与置信区间方法）；数据集公开（1,215 段对话前缀、5,262 条量纲标准），研究者和开发者可据此复现评测或设计更贴近真实使用分布的心理健康评估；分模型、分敏锐度、分用户画像（尤其青少年子集）的结果可作为比较模型行为模式的参考。

**证据与限制：**对话为合成数据，量纲反映专家共识而非临床金标准，专家间合理分歧无法完全消除；各主题占比不代表真实使用中的流行度；LLM 评审受评审模型、提示词与采样方差影响；多语言与跨文化比较仅为描述性，无法分离语言、敏锐度、话题与画像的影响；报告为参考价值，不构成临床证据，也不能推断任何模型对真实用户心理健康的因果效果；基准为单轮（含多轮前缀）评测，作者明确指出其应作为诊断工具而非最终排行榜。

[原文](https://cdn.openai.com/ctf-cdn/MentalHealthBench_A_Comprehensive_Benchmark_of_AI_Capabilities_in_Realistic_Mental_Health_Conversations.pdf)
