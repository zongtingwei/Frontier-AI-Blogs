---
article_id: 6a26561219cf8d7217ab
source_content_hash: 006767222191dae1452742faec06552992e4ab5dc86c553e51b3223c658c4171
generated_at: '2026-11-13T08:35:04+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: d22ca92dcc104e
source_anchor: We use GamePad to synthesize proofs for a simple algebraic rewrite
  problem
validation: schema, Chinese text, exact source anchor, source version
---

# GamePad：用于定理证明的学习环境

文章介绍 GamePad，用于在 Coq 证明助手中探索机器学习方法，利用交互式证明逐步构造机器可检查证明的特点开展有人类监督的研究。作者使用该系统为简单代数重写问题合成证明，并针对 Feit–Thompson 定理的形式化训练基线模型，研究预测剩余证明步数的状态评估任务，以及预测下一证明步骤的策略预测任务。

**阅读价值：**为将定理证明转化为可训练的状态评估与步骤预测任务提供明确范例，适合作为证明辅助研究的环境入口。

**证据与限制：**摘要未给出基线准确率、证明成功率或训练规模；针对 Feit–Thompson 形式化训练模型，不等于系统独立完成了该定理的完整证明。

[原文](https://openai.com/index/gamepad)
