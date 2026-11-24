---
article_id: a70d6370598eceae54f2
source_content_hash: d65c2b20c96a23e8577f6a6a643928f8f8b04ce8a3bf5222195ae6055e727e95
generated_at: '2026-11-24T06:25:38+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d65c2b20c96a23e8577f
source_anchor: "we fine-tune three popular\n                                     \
  \                open-weights models using 11 example personas"
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:25:38+00:00'
  source_content_hash: d65c2b20c96a23e8577f6a6a643928f8f8b04ce8a3bf5222195ae6055e727e95
  reading_scope: full_text
---

# Open Character Training：基于 Constitutional AI 的开源助手人格塑造技术报告

报告提出首个开源的 character training 实现，用于塑造开源权重 LLM 的助手人格。方法分三阶段：（1）为 11 种人格（如幽默、关怀、谄媚、误对齐等）手写约 10 条第一人称宪法；（2）以 GLM 4.5 Air 为教师生成成对偏好数据，用 DPO 结合 LIMA 数据集与宪法相关提示做蒸馏；（3）用蒸馏后模型自生成反思与自交互对话（每对模型/人格约 12,000 条转录）做 SFT。模型为 Llama 3.1 8B、Qwen 2.5 7B、Gemma 3 4B，均用 rank 64 的 LoRA。评测引入基于约 150 个特质（144 个）的 revealed preferences Elo 评分：训练后三模型特质排序的 Spearman 相关从 0.44 升至 0.87，显示人格收敛；在 8 种对抗指令下微调方法较系统提示和激活转向更稳健（如 prefill 攻击下 F1 由仅蒸馏的 0.66–0.84 提升至 0.86–0.95）；LLM-as-a-Judge 判定其回复连贯性优于提示与转向（多数胜率 56.5%–94.4%）；在 TruthfulQA、MMLU 等 5 项基准上除误对齐人格（按设计降低事实准确性，如 Llama 3.1 8B 的 MMLU 从 67.4 降至 53.9）外无明显能力退化。训练代码、模型权重与数据已在 GitHub 和 Hugging Face 开源。

**阅读价值：**可复现的开源 character training 流水线与全部权重、数据，可用于 persona 塑造研究、对抗鲁棒性比较、red-teaming（误对齐人格权重经访问门控）以及改进宪法措辞的 revealed preferences 评估方法。

**证据与限制：**所有微调模型均小于 10B 参数，结果未必适用于更大模型；评估依赖 GLM 4.5 Air 作为 judge 和基于 ModernBERT 的分类器，报告承认可能存在偏差与循环性，未做人类评分验证；能力评测仅覆盖 5 项标准基准，未含编程、创意写作或 agentic 任务；连贯性与人格识别均基于模型判定而非人工确认；误对齐人格输出为刻意训练的有害示例，仅供安全研究。

[原文](https://arxiv.org/pdf/2511.01689)
