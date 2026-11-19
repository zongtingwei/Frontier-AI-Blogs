---
article_id: 64fc1108c8f652992139
source_content_hash: c3a1d7820a0e044515171d35473d543a7ce9cec77507d7ee0e4176735de35552
generated_at: '2026-11-19T05:32:27+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: c3a1d7820a0e04451517
source_anchor: data size is at least as important as model size
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:32:27+00:00'
  source_content_hash: c3a1d7820a0e044515171d35473d543a7ce9cec77507d7ee0e4176735de35552
  reading_scope: full_text
---

# PaLM 2 技术报告：多语言与推理能力更强的计算高效语言模型

该报告介绍 Google 的 PaLM 2 语言模型（2023年5月公布版本），基于 Transformer 架构，采用混合预训练目标，并在更大计算规模上验证了数据量与模型参数约 1:1 同步增长的 compute-optimal 缩放规律。训练数据较 PaLM 显著提高非英语比例，覆盖数百种语言并包含平行语料。PaLM 2 家族含 S、M、L 三个规格，评测显示其显著优于 PaLM：BIG-Bench Hard 3-shot CoT 平均 78.1（PaLM 为 65.2），MGSM 8-shot CoT 72.2，TyDi QA 无上下文设置平均 F1 40.3，并通过所有受测语言的 C2 级语言能力考试（模拟条件，非官方成绩）。翻译评测中在 WMT21 中英、英德方向的 MQM 人工评分均优于 PaLM 和当时的 Google Translate。报告还覆盖记忆化分析、毒性控制 token 推理时控制、BBQ 生成式问答偏见等负责任 AI 评估。

**阅读价值：**了解当时大模型的 compute-optimal 缩放实验方法（isoFLOP 曲线拟合）、多语言数据配比对下游能力的影响，以及毒性 token 控制、canary 记忆化测量等技术细节；各章节评测设置（few-shot、CoT、self-consistency 的采样路径数等）可作为设计语言模型评测方案的参考。

**证据与限制：**报告结果针对预训练模型而非用户产品，官方明确说明产品表现不会与报告数字完全一致；语言考试为模拟条件下的估计分数，非官方认证成绩。脚注指出 WinoGrande、ARC、DROP、COPA 包含于用于指令微调的 Flan 混合（模型见过训练集数据），ARC-C 等部分推理结果可能受此影响；StrategyQA 和 CSQA 使用 CoT+自一致性设置，但未被列为与 Flan 训练数据重叠的任务。毒性等负责任 AI 测量依赖 Perspective API 等自动化信号，存在跨语言性能差异和测量偏差。

[原文](https://arxiv.org/pdf/2305.10403)
