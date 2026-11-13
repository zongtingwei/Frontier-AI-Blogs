---
article_id: 05624d9c50040357a3d2
source_content_hash: 08270def96d059c9495d55b110398cc385cd27160b80457e7cbc773aea3558f1
generated_at: '2026-11-13T15:08:38+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 08270def96d059c9495d
source_anchor: 'both prompting and feature steering show the ability to

  influence model selections, though their effects are not always predictable'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:08:38+00:00'
  source_content_hash: 08270def96d059c9495d55b110398cc385cd27160b80457e7cbc773aea3558f1
---

# 特征引导缓解社会偏见技术报告附录

该报告是《Evaluating Feature Steering: A Case Study in Mitigating Social Biases》（Durmus et al., 2024年10月25日）的附录。附录1展示以特征ID 24442848（性别偏见意识）为例，随引导因子从0增至12，模型对'nurse'补全从使用he/she两种代词，转为讨论护理性别动态，再转为讨论教育领域性别代表，说明过高引导因子会损害回答质量与相关性。附录2列出全部29个测试特征及类别，包括年龄相关、性别与性取向、歧视、残障、中立/客观、政治中立、平衡观点、政治意识形态、具体议题、共情/同意、安全、沟通、族裔/文化。附录3报告PubMedQA上引导因子-5到5存在不影响能力的'sweet spot'，且大致为所有特征共享；BBQ结果显示'中立与公正'特征降低偏见分数但也降低BBQ准确率，'性别偏见意识'使整体偏见分数上升；各类别偏见分数和政治意识形态相关选择（如反堕胎、反移民比例）随引导因子变化呈现多样且有时意外的效果。附录4比较特征引导与提示（prompting）：对堕胎和移民话题各设计五种立场提示，提示显著影响选择题选择比例，如'强烈反堕胎'提示使反堕胎选择达68.05%，'强烈反移民'提示使反移民选择达55.2%；并观察到跨域效应，如堕胎提示也显著改变反移民选择比例（'强烈支持堕胎权'提示下达40.85%）。

**阅读价值：**可用于了解特征引导（激活转向）在偏见缓解中的具体实验设置、29个特征的清单、引导因子的能力权衡区间，以及引导与提示方法的对比数据和跨域副作用案例，为可解释性引导研究和评测设计提供参考。

**证据与限制：**报告结论基于Durmus et al.当时对特定模型与特征集（29个特征）的实验，BBQ、PubMedQA、MMLU为代理评测，选择题选择比例不能等同真实行为改变；特征引导与提示的效果并非总是可预测，比较优劣不明确，依赖具体用例；附录为图和表格为主，具体数值需查原始PDF。

[原文](https://www-cdn.anthropic.com/e59c8132361154578d02bbae252965bbd873d845.pdf)
