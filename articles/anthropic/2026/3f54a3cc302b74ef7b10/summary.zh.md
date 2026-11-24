---
article_id: 3f54a3cc302b74ef7b10
source_content_hash: 86eeac532a38931c7eec125dfe274f9182a06f363a3038d3097f33d77e5670b5
generated_at: '2026-11-24T06:03:48+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 86eeac532a38931c7eec
source_anchor: we select neurons by what makes them fire and what they contribute
  to a model’s output
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:03:48+00:00'
  source_content_hash: 86eeac532a38931c7eec125dfe274f9182a06f363a3038d3097f33d77e5670b5
  reading_scope: full_text
---

# Anthropic博客：用神经元基做可解释性的安全应用

博客介绍在开源权重模型中，直接用MLP神经元（无需额外训练或标注）作为检测和导向工具。神经元在概念检测上AUROC达0.903，超过文本搜索和稀疏自编码器基线；零样本神经元探针在16个安全评测集中的多数上胜过文本搜索，部分接近有标注训练的探针；神经元导向效果与训练导向向量相当（21%诱发率）。对比微调模型与基础模型的神经元可辅助盲审计（75%正确率，仅看输出为40%），并发现23个WMDP-cyber遗忘检查点中有14个在cloze评分下仍将正确答案排第一，说明多数遗忘方法似乎只是隐藏而非删除知识。

**阅读价值：**了解无需标注数据的可解释性方法如何用于快速响应新危害类别、审计微调模型中的后门触发词，以及评估遗忘方法是否真正删除知识；提供了概念检测、安全分类、模型审计和遗忘检查点分析的具体实验数据与对比基线。

**证据与限制：**结果主要来自Llama-3.1-8B-Instruct等开源模型上的短微调和LoRA，未测试完整后训练等长训练；神经元选择依赖Claude读取描述与readout，无法检查神经元在无害同主题文本上的激活，在WMDP-cyber安全新闻上零样本探针明显落后于有40个标注的探针（AUROC 0.49对0.95）；遗忘结论限于所检查的23个检查点，属于官方报告的参考价值。

[原文](https://alignment.anthropic.com/2026/neuron-basis-applications)
