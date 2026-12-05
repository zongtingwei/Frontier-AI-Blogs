---
article_id: 5e213a573c9a59af412f
source_content_hash: 0fba7366a68b8b6a5f139f9481182e286430c2ebe3e919ac8fb6ad26a2479682
generated_at: '2026-12-05T01:15:52+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 0fba7366a68b8b6a5f13
source_anchor: can perform diverse protein modeling and design tasks using only reasoning
  and code
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-05T01:15:52+00:00'
  source_content_hash: 0fba7366a68b8b6a5f139f9481182e286430c2ebe3e919ac8fb6ad26a2479682
  reading_scope: full_text
---

# GPT-6 通用蛋白质生物模型技术报告：超越专用模型

该报告由 OpenAI 生命科学团队发布（2026年11月24日），评估 GPT-6 系列模型（GPT-5.6、GPT-6、GPT-6.2 及内部模型）在不调用预训练专用蛋白质模型、仅靠推理和自写代码（intrinsic capability，标准设置下不可联网）的情况下完成蛋白质建模与设计的能力。计算评测显示：GPT-6.x 在 minibinder 从头设计（蛋白质及小分子、DNA、RNA 靶点）、motif 支架（MotifBench 上内部模型汇总成功率 43.7% 对 RFdiffusion 的 27.8%）、逆折叠（匹配或超过 ProteinMPNN/AbMPNN）、蛋白-蛋白与蛋白-小分子对接（PoseBusters 中位配体 RMSD 0.34 Å 对 DiffDock-L 的 1.89 Å）、侧链堆积和变异效应预测（超过 ESM2 零样本基线）等任务上接近或超过专用模型；但单体全局折叠预测仍显著落后（内部模型在 RCSB 上平均 lDDT 仅 0.40，远低于 ESMFold2 的 0.943）。湿实验方面，用预发布版 GPT-6.2 设计的 minibinder 骨架配合 SolubleMPNN 序列在五个靶点上均获得命中（BLI 命中率 2.2%–40%，IL-17A 结合剂 KD 达 1.21 nM）；逆折叠实验在五靶点获得 123 个命中，其中 38 个与亲本序列同一性仅 30–50%；抗体 CDR 逆折叠 128/182 命中 IL-4Rα，治疗性抗体（包括 pembrolizumab、tislelizumab 等六种）重设计 179/272 通过 PD-1/PD-L1 结合筛选。所有实验均依赖专用结构预测模型（ESMFold2、Boltz-2 等）筛选候选。报告还通过推理轨迹分析展示了模型用代码构建坐标、迭代几何与化学检查的工作方式。

**阅读价值：**了解通用 LLM 在蛋白质设计各子任务上的详细量化表现与专用模型基线对比，可据此判断哪些环节（结合剂设计、逆折叠、对接、变异效应排序）适合用通用模型替代或辅助专用工具；报告的推理轨迹分析（第6章及附录E）展示了 LLM 用代码逐步构建和校验蛋白质结构的实际工作流程；湿实验命中率与 BLI 亲和力数据可作为设计-实验流程规划的参考。

**证据与限制：**报告由 OpenAI 自行撰写并评估自家预发布模型，内部模型细节未公开，无法独立复核；湿实验仅验证结合（BLI），未测试功能活性、体内效果、可开发性或免疫原性；逆折叠任务存在记忆化风险的提示（报告自认需在非公开、低相似度结构上验证泛化性）；变异效应预测中模型可能已在训练中接触相关序列与实验数据，不满足与 ESM2 相同的零样本标准；单体全局折叠能力仍明显落后于专用模型；对接评测基于结合态（holo）构象，未覆盖 apo-to-holo 构象变化；所有 KD 为表观亲和力，单剂量筛选与剂量响应存在约中位 3.04 倍误差。

[原文](https://cdn.openai.com/pdf/gpt-6-a-universal-foundation-model-for-protein-biology.pdf)
