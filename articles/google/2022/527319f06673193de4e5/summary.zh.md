---
article_id: 527319f06673193de4e5
source_content_hash: 8f3d914569bcfc489254a607ff6a884ca9b284fa701604829cf955695022d28c
generated_at: '2026-11-16T15:44:06+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 8f3d914569bcfc489254
source_anchor: Flan-PaLM achieves state-of-the-art accuracy on every MultiMedQA multiple-choice
  dataset
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:44:06+00:00'
  source_content_hash: 8f3d914569bcfc489254a607ff6a884ca9b284fa701604829cf955695022d28c
  reading_scope: full_text
---

# Med-PaLM 技术报告：大语言模型编码临床知识

该报告（arXiv:2212.13138）介绍 MultiMedQA 医学问答基准，包含 MedQA、MedMCQA、PubMedQA、LiveQA、MedicationQA、MMLU 临床子集六个公开数据集及新构建的 3375 条消费者搜索健康问题数据集 HealthSearchQA。基于 5400 亿参数的 PaLM 及其指令微调版 Flan-PaLM，结合少样本、思维链与自一致性提示，Flan-PaLM 在多个选择题基准上达到当时最优：MedQA（4选项）67.6%、MedMCQA 57.6%、PubMedQA 79.0%，MedQA 较此前最优高逾 17%。针对长式回答的不足，报告提出指令提示微调（instruction prompt tuning），用约 40 个临床医生撰写的示例训练得到 Med-PaLM。由 9 名临床医生与 5 名非专家进行的人类评估显示：Med-PaLM 回答与科学共识一致的比例为 92.6%（Flan-PaLM 为 61.9%，临床医生为 92.9%），潜在致害比例从 29.7% 降至 5.9%（临床医生 5.7%），含偏见信息比例从 7.9% 降至 0.8%，但在不当内容（18.7%）和有用性（80.3%，医生 91.1%）方面仍逊于临床医生。报告还观察到模型规模从 8B 到 540B 约带来 2 倍性能提升，并用自一致性作为不确定性代理做选择性预测（0.45 弃答比例下 MedQA 准确率达 82.5%）。

**阅读价值：**可用于了解医学问答基准的构成与多维度人类评估框架（科学共识、潜在危害、理解/检索/推理、缺失与不当内容、偏见、有用性），以及参数高效域对齐方法 instruction prompt tuning 的具体做法与消融结果；其中的评估维度设计对医疗大模型的评测和安全性分析具有参考价值。

**证据与限制：**结果基于 2022 年底的模型与数据集，均为选择题准确率或主观人类评分，不构成临床有效性验证；评估仅由单名临床医生或非专家对每条回答打分，样本量有限（140 个长式问题），且主要为英文数据集，未覆盖真实临床工作流。报告作者明确指出这些模型尚不适用于真实临床场景，公平性、偏见和时效性评估均属初步。

[原文](https://arxiv.org/pdf/2212.13138)
