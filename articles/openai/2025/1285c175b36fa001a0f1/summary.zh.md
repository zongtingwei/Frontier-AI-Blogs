---
article_id: 1285c175b36fa001a0f1
source_content_hash: f36174b7e57fc818514e10c9af2d22281152f9132437d54757488e1fbf90c04e
generated_at: '2026-11-13T06:29:58+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 349bd5989c11a9
source_anchor: we force the vast majority of the model’s weights to be zeros.
validation: schema, Chinese text, exact source anchor, source version
---

# 通过稀疏回路理解神经网络

研究通过将类似 GPT-2 架构语言模型的大多数权重强制设为零，尝试在训练阶段形成更易解释的计算结构。团队在简单算法任务中裁剪出仍能完成任务的小回路，并用引号匹配展示可追踪的计算步骤及删除关键连接后的失效现象。结果显示，固定规模下稀疏性带来能力与可解释性的权衡，而增大模型规模可改善这一权衡，较复杂行为目前仍只有部分解释。

**阅读价值：**为机制可解释性研究提供训练时塑造结构的思路，并展示如何通过回路裁剪与连接删除检验某个局部机制对任务的作用。

**证据与限制：**实验模型远小于前沿模型，大量计算仍未解释；稀疏训练存在效率问题，简单任务上的结果不能保证扩展到更强系统或完整解释复杂行为。

[原文](https://openai.com/index/understanding-neural-networks-through-sparse-circuits)
