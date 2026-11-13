---
article_id: e0a6a2885ecc52224784
source_content_hash: 7725900cf5b49a505d8698959e03fd484e9a87a1a00d17b9dcaa255a93bb0884
generated_at: '2026-11-13T15:41:17+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 7725900cf5b49a505d86
source_anchor: We found that calibration tends to improve with model size/capability
  and with additional few-shot examples.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:41:17+00:00'
  source_content_hash: 7725900cf5b49a505d8698959e03fd484e9a87a1a00d17b9dcaa255a93bb0884
---

# 语言模型在多大程度上知道自己知道什么：置信度校准与自我评估报告

报告研究8亿至520亿参数语言模型能否判断答案正确性、预测自身答题能力，在BIG Bench、MMLU等选择题及知识问答、文本补全、数学和代码生成任务上，以校准误差、AUROC和Brier分数评估；结果显示，明确展示字母标记选项、增大模型规模及提供少量示例通常改善校准，但加入“以上皆非”会损害准确率与校准。研究先生成答案，再询问其正确概率P(True)，发现展示同题五个候选答案尤其有助于短答案任务，少样本示例进一步改善校准，筛选P(True)>0.5的回答可提高保留子集的准确率；另以每题30次温度为1的采样结果训练附加价值头及整个模型，预测尚未看到具体答案时的答对概率P(IK)。仅用TriviaQA训练的520亿参数分类器具有部分跨任务区分能力，但在LAMBADA上AUROC为0.606、Brier分数为0.431，纳入四类任务训练后分别改善至0.853和0.108；相关资料和正确数学提示通常提高预测置信度，错误提示仍可能误导模型，因此结果支持有限的自我评估能力，不能证明普遍可靠的自我认知。

**阅读价值：**可作为设计答案筛选、答题前置信度预测及跨领域校准实验的研究参考：分别评估具体答案的P(True)与问题层面的P(IK)，并结合AUROC、校准误差和条件准确率，避免把区分正确答案的能力等同于概率可信度。

**证据与限制：**证据主要来自当时的预训练模型和有限基准，不能直接外推到长篇开放对话或其他微调模型；少样本评估使用同一评测分布的示例，跨分布校准明显较弱。P(IK)标签是特定采样条件下的经验答对率，可能包含猜中因素；低Brier分数也可能来自多数答案错误时的平凡低概率预测。报告未解决故意欺骗，也未区分客观真相与人类文本中的说法。

[原文](https://arxiv.org/pdf/2207.05221)
