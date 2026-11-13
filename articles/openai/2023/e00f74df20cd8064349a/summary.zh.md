---
article_id: e00f74df20cd8064349a
source_content_hash: 056d5d4de1cea5aadc41e26f45fd018ddeabb03df64eef0eeacfffa40a907700
generated_at: '2026-11-13T15:08:49+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 056d5d4de1cea5aadc41
source_anchor: GPT-4 exhibits human-level performance on various professional and
  academic benchmarks, including passing a simulated
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:08:49+00:00'
  source_content_hash: 056d5d4de1cea5aadc41e26f45fd018ddeabb03df64eef0eeacfffa40a907700
---

# GPT-4 技术报告

报告介绍 GPT-4，一个基于 Transformer 的大规模多模态模型，可接受图像和文本输入并生成文本输出，经 RLHF 后训练对齐。报告强调可预测扩展：用不超过 GPT-4 1/1000 至 1/10000 计算量训练的小模型拟合幂律，准确预测了最终损失和 HumanEval 子集的通过率。能力评测方面，GPT-4 在多个人类考试中达到高水平，模拟统一律师资格考试约在考生前 10%（GPT-3.5 在后 10%）；MMLU 达 86.4%，超过 24/26 种语言的英文 SOTA；HumanEval 67.0%，GSM-8K 92.0%（部分训练数据混入）。安全方面，禁用内容响应率较 GPT-3.5 降低 82%，敏感请求合规率提高 29%，RealToxicityPrompts 有毒输出为 0.73%。报告还详述专家红队测试、基于规则的奖励模型（RBRM）安全管线、数据污染检查（多数考试影响很小）及 System Card 中的风险评估。局限包括幻觉、校准在 RLHF 后下降、知识截止于 2021 年 9 月左右，且出于竞争与安全考虑未披露架构、模型规模和训练细节。

**阅读价值：**了解 GPT-4 当时报告的能力评测方法（考试模拟、污染检查、基准对比）、可预测扩展方法（损失与能力的外推预测）以及安全缓解（RBRM、专家红队、System Card 风险分析）的具体做法与数值结果，可作大模型评测与安全报告设计的参考。

**证据与限制：**报告为 OpenAI 自报结果，未公开架构、参数量、训练数据与计算量细节；GSM-8K 部分训练集混入预训练，成绩介于真实少样本迁移与基准专项调优之间；评测基于特定模型快照，部分考试存在数据污染（如 GRE Writing、AP 英文作文 100% 污染）；RLHF 后模型校准显著下降；防越狱缓解仍可被绕过。

[原文](https://arxiv.org/pdf/2303.08774)
