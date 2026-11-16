# Qwen2.5-Math-PRM 与 ProcessBench：数学推理过程监督

[阿里 Qwen 博客索引](../../../../indexes/zh/qwen/README.md) · [按年份浏览](../../../../indexes/zh/qwen/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-01-14

博客发布用于数学推理过程监督的过程奖励模型 Qwen2.5-Math-PRM-7B 和 72B（基于 Qwen2.5-Math-Instruct 微调），以及含 3400 个测试用例的步级基准 ProcessBench，测试用例由人工专家标注错误步骤位置。官方评测显示 PRM-7B 在 BoN 评测中平均超过 maj@8 基线 1.4%，在 ProcessBench 上超过 GPT-4o 但仍低于 o1-mini；研究还指出仅用响应级 BoN 评估 PRM 存在偏差。

### 用途

可了解过程奖励模型的训练与评估现状、BoN 评估的局限，以及 ProcessBench 作为步级错误识别基准的构成；模型与基准当时均开源，可用于推理过程监督研究。

### 证据与限制

评测限于竞赛级和奥赛级数学题，未涉及其他领域；PRM 属于研究参考价值，博客明确不涉及其对实际应用效果的验证；相关结论详见所附两篇论文。

[原文](https://qwenlm.github.io/blog/qwen2.5-math-prm)
