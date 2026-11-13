---
article_id: 227c865a2154436efcc7
source_content_hash: b21e44f76f9af25d2318584a7241a371b664ee27a15be67b08de2f5a43026aa0
generated_at: '2026-11-13T15:08:50+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: b21e44f76f9af25d2318
source_anchor: We report the development of GPT-4, a large-scale, multimodal model
  which can
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:08:50+00:00'
  source_content_hash: b21e44f76f9af25d2318584a7241a371b664ee27a15be67b08de2f5a43026aa0
---

# GPT-4 技术报告：能力评测、可预测扩展与安全分析

报告介绍 GPT-4，一个可接受图像和文本输入、输出文本的大规模多模态 Transformer 模型，经下一 token 预测预训练并用 RLHF 微调。报告未公开模型架构、参数规模、训练算力和数据构建细节。在可预测扩展方面，团队用最多少 1000–10000 倍算力训练的小模型拟合缩放律，准确预测了最终 loss 和 HumanEval 子集的通过率。能力评测方面，GPT-4 在未专门训练的情况下于多项模拟考试达到人类水平：模拟 Uniform Bar Exam 约 298/400（约前 10%），GPT-3.5 为约后 10%；MMLU 86.4%（5-shot），GPT-3.5 为 70.0%；HumanEval 67.0%；GSM-8K 92.0%（注意部分训练集混入了 GSM-8K/MATH 数据）。翻译版 MMLU 上，GPT-4 在 26 种语言中的 24 种超过英语现有最优模型。在 5214 条真实用户提示上，GPT-4 回答在 70.2% 的提示上比 GPT-3.5 更受标注者偏好。局限性方面：仍会幻觉、上下文窗口有限、不从经验学习、不完全可靠；预训练校准良好但 RLHF 后校准下降；报告称幻觉相对 GPT-3.5 降低 19 个百分点。安全方面，50 余名专家红队测试，违规内容响应率较 GPT-3.5 降低 82%，RealToxicityPrompts 有毒生成率 0.73%（GPT-3.5 为 6.48%），但 jailbreak 仍存在。

**阅读价值：**可作为了解 GPT-4 官方能力评测数据（考试、MMLU、HumanEval 等）、缩放律预测方法和安全缓解措施（RBRM、专家红队）的第一手依据；报告附有污染检查、考试评测方法和多语言 MMLU 详细附录，适合用于方法复现和评测设计参考。

**证据与限制：**报告为模型自报结果，不含架构、参数量和训练细节，无法独立验证；部分基准存在污染（如 DROP 约 21%、HumanEval 25%），GSM-8K 训练数据被有意混入，结果介于 few-shot 与针对基准调优之间；幻觉降低、安全指标提升均为 OpenAI 内部评测；考试为模拟考试条件，非真实考试；数据截止 2021 年 9 月，不反映后续版本。

[原文](https://cdn.openai.com/papers/gpt-4.pdf)
