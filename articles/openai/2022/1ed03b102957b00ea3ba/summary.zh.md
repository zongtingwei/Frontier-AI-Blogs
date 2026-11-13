---
article_id: 1ed03b102957b00ea3ba
source_content_hash: fc7fb3018662d549df61c6dcc49c0e214a880594384f1f9bff6236a22d290584
generated_at: '2026-11-13T15:42:25+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: fc7fb3018662d549df61
source_anchor: We show that a GPT-3 model can learn to express uncertainty about its
  own answers in
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:42:25+00:00'
  source_content_hash: fc7fb3018662d549df61c6dcc49c0e214a880594384f1f9bff6236a22d290584
---

# 训练 GPT-3 用自然语言表达校准的不确定性

报告研究如何让1750亿参数的 GPT-3 用百分比或置信度类别表达自身答案正确的概率，构建包含21类算术任务的 CalibratedMath；实验固定模型的零样本答案，以各子任务的经验正确率作为监督标签，构造约一万条训练样本，并依据训练集逐题概率误差在约2700条样本处提前停止训练，评估重点是置信度校准而非答题准确率提升。在加减法相关任务上训练后，数字表达方式在多答案测试集上的均方误差为0.220，优于零样本答案概率的0.374、微调间接概率的0.337及常数基线的0.341；但在乘除法测试集上，其误差为0.155，仅接近常数基线的0.153，且逊于两种基于模型输出概率的方法，说明优势取决于分布变化类型。采用输出词元概率加权解码时，50个随机上下文示例的校准表现接近微调模型；启发式对照和嵌入线性探针提供了模型利用既有不确定性相关特征的初步证据，但未证明这种能力能推广到其他学科或长文本问答。

**阅读价值：**为设计可直接输出置信度的问答系统提供训练与评测参考，尤其适用于存在多个正确答案、难以直接用答案字符串概率衡量可信度的任务；同时展示如何分别用均方误差和分箱校准误差检查概率预测质量与校准程度。

**证据与限制：**证据主要来自单一 GPT-3 模型的算术任务，跨任务变化仍局限于相近内容和格式；子任务平均正确率并非逐题理想标签，模型在多答案测试上仍偏低估信心。均方误差同时反映校准与概率预测的锐度；少样本实验使用词元概率，不能据此声称该设置完全不依赖 logits。嵌入来自经过语义相似度微调的模型，对潜在不确定性表征及“诚实”的解释仍属初步推断。

[原文](https://arxiv.org/pdf/2205.14334)
