---
article_id: 3f54a3cc302b74ef7b10
source_content_hash: 7059f486254ca1c5dde1aaa80ebf8c91027c60b1fbc771a215d205216b49b5ad
generated_at: '2026-12-31T05:26:14+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 7059f486254ca1c5dde1
source_anchor: These neurons generally detect harmful text better than keyword or
  similarity search, though usually less well than classifiers
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-31T05:26:14+00:00'
  source_content_hash: 7059f486254ca1c5dde1aaa80ebf8c91027c60b1fbc771a215d205216b49b5ad
  reading_scope: full_text
---

# 回归神经元可解释性（二）：用模型自身神经元做安全检测、操控与审计

博客介绍在开源权重模型（主要为 Llama-3.1-8B-Instruct）上，不训练、不用标注，直接依据神经元的激活描述、J-lens 读出和权重变化来挑选 MLP 神经元。无标签的神经元探测器在 AxBench 概念检测上 AUROC 达 0.903，超过文本搜索与稀疏自编码器基线；零样本安全分类在 16 个评测集中的 11 个胜过文本搜索，其中 4 个追平用 400 条标签训练的线性探针；按读出挑选的神经元操控行为出现率为 21%，与训练出的 steering 向量相当。作者还比较微调模型与基座模型的神经元，在 68 个 LoRA 适配器盲审计中，结合读出的审计员对 58 个带隐藏行为的模型有 75% 正确命名该行为（仅看输出为 40%）；用"神经元投票"从权重中定位后门触发词，74 个后门模型平均 54% 的触发词进入前 50。对 23 个 WMDP-cyber 遗忘检查点，14 个在 cloze 评分下仍将正确答案排第一，多数方法类似在 cyber 文本触发时注入扰动的后门，而非真正删除知识。

**阅读价值：**可用于理解无需标注的可解释性安全工具：快速为新伤害类别构建零样本检测器、从权重中审计微调模型的后门与隐藏行为、以及评估机器遗忘方法是否真的删除知识而非掩盖，均给出具体方法（神经元投票、贡献恢复）与量化结果。

**证据与限制：**结果限于博客测试的开源权重模型与短微调/LoRA 模型生物体，未测试完整后训练等更长训练；神经元选择未检查其在无害同主题文本上的激活，在 WMDP-cyber 新闻类文本上零样本探针明显落后于 40 标签探针（AUROC 0.49 对 0.95）；部分审计结论置信度低，遗忘方法的结论仅适用于所检查的检查点，属于研究参考而非已验证的部署方案。

[原文](https://alignment.anthropic.com/2026/neuron-basis-applications)
