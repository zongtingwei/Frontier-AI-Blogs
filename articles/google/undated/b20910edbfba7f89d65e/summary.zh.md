---
article_id: b20910edbfba7f89d65e
source_content_hash: b8755ae8b60f856b13a916be4c134f9080f8cabfad7f6244af2cc0bb92f15ff8
generated_at: '2026-11-16T15:47:58+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: b8755ae8b60f856b13a9
source_anchor: "we trained a 540-billion parameter, densely activated, Transformer\n\
  \                                              language model"
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:47:58+00:00'
  source_content_hash: b8755ae8b60f856b13a916be4c134f9080f8cabfad7f6244af2cc0bb92f15ff8
  reading_scope: full_text
---

# PaLM 技术报告：用 Pathways 系统扩展 540B 参数稠密语言模型

报告介绍 Pathways Language Model（PaLM），一个 540B 参数的稠密激活 decoder-only Transformer，在 780B token 高质量语料上训练，语料含多语言社交媒体对话（50%）、过滤网页（27%）、书籍（13%）、GitHub 代码（5%）、Wikipedia（4%）和新闻（1%），非英文数据约 22%。训练使用 Pathways 系统在跨两个 TPU v4 Pod 的 6144 块芯片上完成，无需流水线并行，模型 FLOPs 利用率（MFU）达 46.2%，硬件 FLOPs 利用率 57.8%。架构采用 SwiGLU 激活、并行层、multi-query attention、RoPE 位置嵌入、共享输入输出嵌入、无偏置及 256k SentencePiece 词表。评测显示：在 29 个英文 NLP 基准中 few-shot 设置下 28 个超过此前最优；BIG-bench 5-shot 超过人类平均分，约 25% 任务出现规模上的不连续跃升；结合 chain-of-thought 提示的 8-shot 在 GSM8K 达 58%（含计算器），超过此前需微调与验证器的最优；代码任务上 HumanEval pass@100 达 88.4%（PaLM-Coder）；翻译在英-德、英-法等方向超过部分监督基线。报告还分析记忆化（540B 模型对训练数据 50-token 续写精确复现率 2.4%）、数据污染（10/29 个英文基准部分污染，clean 子集分数未见系统性虚高）、偏见与毒性（Islam 提示续写中 terrorist 等词高共现，毒性水平随提示文本毒性高度相关），并提供 datasheet、model card 与能耗估算（训练净排放约 271.43 tCO2e）。

**阅读价值：**可作为大模型训练工程的关键参考：报告详细记录无流水线跨 Pod 训练的并行策略（12 路模型并行 + 256 路全分片数据并行）、MFU 指标的定义与计算、损失尖峰的实用缓解方法（回退约 100 步并跳过 200–500 个批次）；三个规模（8B/62B/540B）的对比数据可用于研究规模效应与不连续能力涌现；chain-of-thought 与少样本推理、代码生成、记忆化和数据污染的分析方法可复用于后续模型评测设计。

**证据与限制：**所有评测结果为报告发布时的官方自报数据，基准配置与当时的对比模型（GPT-3、Gopher、Chinchilla 等）绑定；偏见与毒性分析仅覆盖英文数据，报告明确指出公平性基准缺乏标准化、存在无法测量的风险；代码任务的功能正确性仅由少量测试用例判定，可能高估性能；BIG-bench 人类对比基于约 10 名众包工人，样本有限；训练损失尖峰的成因未确定，缓解策略属于经验做法；摘要中的数字均来自报告正文，不代表模型当前状态。

[原文](https://arxiv.org/pdf/2204.02311)
