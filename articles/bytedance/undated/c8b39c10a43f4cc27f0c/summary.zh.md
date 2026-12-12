---
article_id: c8b39c10a43f4cc27f0c
source_content_hash: 498d4194bb0e7d601952a8b7d1e7ef7ea5711fe8f70e318bf52f448a8385c182
generated_at: '2026-12-11T03:19:20+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 498d4194bb0e7d601952
source_anchor: Our code pretraining data is produced by a model-centric data pipeline,
  which predominantly leverages
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:19:20+00:00'
  source_content_hash: 498d4194bb0e7d601952a8b7d1e7ef7ea5711fe8f70e318bf52f448a8385c182
  reading_scope: full_text
---

# Seed-Coder 8B 代码模型技术报告：模型自筛选代码预训练数据

报告介绍 ByteDance Seed 开源的 8B 规模代码模型系列 Seed-Coder，含 base、instruct 与 reasoning 三个变体，核心是用模型中心数据管线替代人工规则：以 DeepSeek-V2-Chat 为 oracle 对 GitHub 代码打分（可读性、模块化、清晰度、可复用性），微调 Llama 2 结构的 1.3B 回归模型作质量评分器，过滤掉约 10% 低质量文件；数据含文件级/仓库级代码、7400 万 GitHub commits（约 1000 亿 token）和约 1.2 万亿 token 的代码相关网页数据，总预训练语料 6 万亿 token，预训练分常规（8K 上下文）与继续预训练（扩到 32K、加高质量与长上下文数据）两阶段。instruct 模型经约 300 万条 SFT 数据加 2 万条偏好对的 DPO 训练；reasoning 模型先用蒸馏 LongCoT 数据 warmup，再用 verl 框架做 GRPO 强化学习，采用渐进扩展序列长度（16K→32K）和 rollout 数等策略。评测显示 Seed-Coder-8B-Base 在 HumanEval 达 77.4、MultiPL-E 8 语言平均 67.6；instruct 模型在 MHPP 36.2%、BigCodeBench 53.3%、FullStack Bench 55.8%、SWE-bench Verified（Agentless）19.2%；reasoning 模型 LiveCodeBench（2410–2502）pass@1 达 53.6%，RL 相比蒸馏模型提升 14.6 分。报告承认仅用 6 万亿 token 且缺乏通用网络与数学数据，自然语言理解受限。

**阅读价值：**了解如何用 LLM 打分器大规模过滤代码预训练数据（含完整评分 prompt、oracle 对比与 MAE 约 0.91 的评分器评估），以及 commits 数据、FIM（SPM 模式）、长上下文拼接、难度感知 SFT、沙盒自校正和 GRPO 课程过滤等具体工程做法，可作构建代码模型数据管线的参考。

**证据与限制：**性能数据为报告作者自报的基准评测结果，与竞品比较依赖其选用的评测设置与时间窗口；报告承认与 Qwen3 等 36 万亿 token 模型相比训练量差距大，通用与数学能力受限，且未验证于实际生产环境；reasoning 模型在 IOI 与 Codeforces 高难度题上仍与顶尖模型有明显差距。

[原文](https://raw.githubusercontent.com/ByteDance-Seed/Seed-Coder/master/Seed-Coder.pdf)
