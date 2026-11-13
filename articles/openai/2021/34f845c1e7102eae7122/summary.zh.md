---
article_id: 34f845c1e7102eae7122
source_content_hash: 339a2f5dd2557f94b19f5668eebf53b3cf102dddc8f21358c6a9d00d85aaf46f
generated_at: '2026-11-13T07:47:41+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 2d24642e800dc8
source_anchor: To solve a new problem at test time, we generate 100 candidate solutions
validation: schema, Chinese text, exact source anchor, source version
---

# 求解数学应用题

研究构建包含约 8500 道、通常需两至八步求解的小学数学应用题数据集 GSM8K，并训练验证器判断模型生成解答的正确性。测试时每题生成 100 个候选解答，再选取评分最高者，官方报告准确率接近直接微调 GPT‑3 的两倍；在与一小组 9 至 12 岁儿童相同的测试题上，系统得分为 55%，儿童为 60%。

**阅读价值：**展示通过多候选生成与学习型验证器提高多步推理表现的方法，适合参考其生成与筛选相结合的评测设计。

**证据与限制：**验证器并非形式化正确性证明，效果依赖足量训练数据及多次采样；儿童对照样本较小，不能代表普遍人类水平，数据规模收益的外推也未被直接验证。

[原文](https://openai.com/index/solving-math-word-problems)
