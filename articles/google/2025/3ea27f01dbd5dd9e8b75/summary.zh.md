---
article_id: 3ea27f01dbd5dd9e8b75
source_content_hash: 59217eac408a816cb8c832f1c547be94c0b6a9afd2c28225873c61062f729ecb
generated_at: '2026-11-16T15:42:41+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 59217eac408a816cb8c8
source_anchor: the final suite score is an average of the four components
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:42:41+00:00'
  source_content_hash: 59217eac408a816cb8c832f1c547be94c0b6a9afd2c28225873c61062f729ecb
  reading_scope: full_text
---

# FACTS Leaderboard 技术报告：大语言模型事实性综合评测套件

该报告介绍 Google 团队构建的 FACTS Leaderboard，一个在 Kaggle 上运行、持续维护的在线事实性评测套件，由四个子榜单组成：FACTS Multimodal（图像问答事实性，约1500题）、FACTS Parametric（闭卷事实问答，2104个QA对）、FACTS Search（需调用搜索 API 的1884个问题，统一使用 Brave Search API）和 FACTS Grounding v2（检查长文本回答是否基于给定文档，更新为 Gemini 2.5 Flash 与 GPT-5 双裁判并新增 v2 提示词）。各子榜用自动裁判模型评分，总分 FACTS Score 为四个子榜准确率的平均值，数据分公开与私有两部分以防过拟合。主要结果显示 Gemini 3 Pro 以68.8分居首，Gemini 2.5 Pro（62.1）和 GPT-5（61.8）次之，最低的 Grok 4 Fast 为36.0，榜首模型平均准确率仅约69%，说明基准仍有较大提升空间。各子榜做了裁判模型与人工标注的一致性验证，如 Multimodal 裁判的 Coverage 与人工判断 Spearman 相关为0.64。

**阅读价值：**可用于了解如何系统评测 LLM 的事实性：四个子榜覆盖视觉、参数知识、搜索工具与文档 grounding 四类信息来源；基准构建方法（如 Parametric 的对抗采样筛选、Search 的四类题目构造、Grounding 的不合格回答判罚机制）可作为设计类似评测的参考；榜单分数可用于横向比较各 API 模型在事实性上的强弱项。

**证据与限制：**结果基于报告发布时（2025-12-11标注）的专有 API 模型与特定评测配置（如 Brave Search、指定裁判模型），模型版本更新后分数会变化；自动裁判与人工判断存在差距（如 Macro F1 约72-78），评分含一定噪声；基准不覆盖视频理解、快速变化信息和工具调用等其他事实性场景；排行榜结果随外部提交动态更新，报告中的具体排名为当时快照。

[原文](https://storage.googleapis.com/deepmind-media/FACTS/FACTS_benchmark_suite_paper.pdf)
