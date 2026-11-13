---
article_id: 24399c3ca2bf9370f2d9
source_content_hash: 9aa563baad9489a15a50596d9e142ff09c11d86b2c3e4e2fb508452a9640c497
generated_at: '2026-11-13T15:43:46+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 9aa563baad9489a15a50
source_anchor: We propose training verifiers to evaluate the correctness of model
  generated
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:43:46+00:00'
  source_content_hash: 9aa563baad9489a15a50596d9e142ff09c11d86b2c3e4e2fb508452a9640c497
---

# 训练验证器提升数学应用题求解能力

报告提出GSM8K数据集，包含约8500道经人工编写和复核的小学数学应用题，划分为约7500道训练题与1000道测试题，通常需要二至八步基本算术运算，并提供自然语言解答；实验以GPT-3初始化模型，加入计算器标注及测试时计算支持，比较单次生成与多候选验证。方法将生成器微调两轮，为每道训练题采样100份解答，仅按最终答案是否正确生成标签，再训练独立验证器一轮；验证器结合语言建模目标逐词预测整份解答正确的概率，测试时从100份候选中选出最高分解答，完整训练集上的60亿参数验证方案略优于1750亿参数单次生成微调基线，报告将其描述为约等于模型规模扩大30倍的性能收益，且数据增加时验证方案提升更明显。消融显示逐词预测较整份解答预测更不易过拟合，辅助语言建模与残差dropout有助于提升表现，扩大生成器比扩大验证器更有效；但小数据集上验证无益，60亿参数实验的候选数超过约400后表现反而下降，且最终答案正确仍可能掩盖推理错误，因此验证分数不能视为严格的数学证明。

**阅读价值：**可作为研究多候选生成、答案排序和测试时计算分配的实验参考；数据规模、生成器与验证器容量、候选数量及正则化消融，有助于区分生成覆盖不足和验证判断失误。

**证据与限制：**结论主要来自GSM8K及配有计算器的GPT-3实验，不能直接外推至更复杂数学推理；约30倍是特定性能比较，并非计算成本节省。1750亿参数验证结果仅有一次运行，数据复核仍发现约1.7%的题目存在分歧；原计算器实现含小错误，报告称修复后完整训练集上的验证表现约提高1%。

[原文](https://arxiv.org/pdf/2110.14168)
