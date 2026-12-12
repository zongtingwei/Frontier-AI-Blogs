---
article_id: 27e9c2e640bd6d1e8314
source_content_hash: 29938b87820b29ab6247977913fcca0c5405b5b123a00768f363a2129e3bc49a
generated_at: '2026-12-11T03:19:05+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 29938b87820b29ab6247
source_anchor: "featuring 20B activated\n  and 200B total parameters"
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:19:05+00:00'
  source_content_hash: 29938b87820b29ab6247977913fcca0c5405b5b123a00768f363a2129e3bc49a
  reading_scope: full_text
---

# Seed1.5-Thinking 技术报告：基于强化学习的推理模型

报告介绍字节跳动 Seed 团队于2025年4月发布的推理模型 Seed1.5-Thinking，为 MoE 架构（总参数200B、激活20B），先回答前进行思考链推理。训练流程为先对约40万样本（30万可验证问题+10万非可验证数据）做 SFT（截断32,000 token、两轮、峰值学习率2×10⁻⁵），再进行统一强化学习：RL 数据含约10万道清洗后的竞赛级 STEM 题、带单元测试的代码题、约1万个可自动生成与验证的逻辑谜题（如24点、数独），以及创意写作等非可验证数据；奖励侧采用带思考过程的 Seed-Thinking-Verifier（人工标注456样本测试集上准确率99.3%）和成对生成式奖励模型。算法上报告 VAPO/DAPO 框架及 Value-Pretraining、Decoupled-GAE、Clip-Higher、动态采样等技术，基础设施采用流式 rollout（报告称迭代速度约为同步框架3倍）、TP/EP/CP+FSDP 混合并行与 FP8 推理量化。评测结果：AIME 2024 86.7、AIME 2025 74.0、BeyondAIME 48.0、GPQA diamond 77.3、Codeforces pass@8 55.0、ARC-AGI 39.9；与 DeepSeek R1 对比的人类评估中非推理任务胜率高8.0%。报告同时发布两个内部基准 BeyondAIME（100道专家新编数学题）和基于近12场 Codeforces 比赛的评测集。

**阅读价值：**可用于了解大规模 RL 训练推理模型的具体配方：数据清洗与构造方法（如选择题改填空、答案整数化）、思考式验证器设计、长 CoT RLHF 的稳定性技术与 RL 基础设施实现，对复现或设计推理模型训练流程有直接参考价值；BeyondAIME 等基准可用于更细分辨的数学能力评测。

**证据与限制：**所有评测分数为报告自报结果，部分任务（如 SWE-bench verified*）来自内部沙盒环境，可能与其他公开结果不可直接比较；非推理任务优势来自自建测试集和人类评估，样本与场景设置未完全公开；AIME 2024 平均32次采样、GPQA 平均8次采样的设置与单次评测不可直接对比；RL 算法排名一致性结论基于有限步数的消融实验。

[原文](https://raw.githubusercontent.com/ByteDance-Seed/Seed-Thinking-v1.5/main/seed-thinking-v1.5.pdf)
