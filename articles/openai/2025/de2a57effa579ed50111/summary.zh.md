---
article_id: de2a57effa579ed50111
source_content_hash: f11c245f7d0357b9b1571172fe58fd6b0917adb3e5377f50b19e0c7b0fe01ccc
generated_at: '2026-11-13T15:07:41+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f11c245f7d0357b9b157
source_anchor: language models are optimized to be good test-takers, and guessing
  when uncertain improves test performance
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:07:41+00:00'
  source_content_hash: f11c245f7d0357b9b1571172fe58fd6b0917adb3e5377f50b19e0c7b0fe01ccc
---

# 语言模型为何产生幻觉：预训练统计学根源与评测激励分析

报告（arXiv:2509.04664，Kalai、Nachum、Vempala、Zhang，OpenAI 与 Georgia Tech，2025年9月4日）从计算学习理论角度解释幻觉成因。作者将生成错误归约为 Is-It-Valid（IIV）二分类问题，证明生成错误率约为 IIV 误分类率的 2 倍以上，且即使训练数据完全无错，预训练的交叉熵目标也会导致校准模型必然产生错误。对无规律可学的“任意事实”（如生日），报告给出下界：幻觉率至少接近训练数据中仅出现一次的事实比例（singleton rate），该结果推广并强化了 Kalai-Vempala 2024 的 Good-Turing 缺失质量界。报告还分析了弱模型（如 trigram、字符计数）、分布偏移、GIGO、计算难解性等错误因素。针对后训练阶段，报告以学生考试类比说明：主流评测普遍采用二值 0-1 评分（GPQA、MMLU-Pro、IFEval、BBH、MATH、MuSR、SWE-bench、HLE 等十项评测中仅 WildBench 给弃答部分分数），在二值评分下猜测严格优于回答“不知道”，从而使幻觉像传染病一样持续。作者提议在现有主流评测的题目说明中显式声明置信阈值 t（错误扣 t/(1−t) 分、正确得 1 分、IDK 得 0 分），使弃答在置信度低于 t 时成为最优策略，并以此定义可审计的“行为校准”。

**阅读价值：**帮助评测设计者理解幻觉并非神秘现象，而是预训练统计压力与二值评分激励共同作用的结果；报告给出的显式置信阈值评分方案（如 t=0.5/0.75/0.9）可直接用于改造现有 benchmark 的计分规则，促使模型学会表达不确定性而非盲目猜测。

**证据与限制：**结论主要为统计理论与评测分析，理论假设训练数据无错、事实表述格式唯一，实际错误率可能更高；改进评分需排行榜采纳方能生效，属社会技术问题。文中模型行为示例（DeepSeek-V3 生日与计数错误等）为 2025 年 5 月对特定模型的实测，不具普遍性；显式置信阈值的具体取值有一定任意性，与真实应用风险未必对应。

[原文](https://arxiv.org/pdf/2509.04664)
