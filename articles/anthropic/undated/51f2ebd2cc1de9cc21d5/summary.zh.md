---
article_id: 51f2ebd2cc1de9cc21d5
source_content_hash: 49f7f732514c1ce88a057ddd0e5ef3bf01a9e4577a9e6b1bbba9fa10c0724a58
generated_at: '2026-11-13T08:12:18+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 3849c63f9cbef3
source_anchor: The top heads identified by the OV tally method above also had the
  largest coefficients
validation: schema, Chinese text, exact source anchor, source version
---

# 神经网络回路研究进展：2024 年 9 月

这期研究简报介绍两项初步探索：团队在十八层模型中结合权重分析、独立成分分析、消融和归因方法，复现促进数字、日期等序列递进的后继注意力头，但不同方法的排名并不完全一致。另一实验在 Claude 3 Sonnet 的稀疏自编码器训练中加入合成生物安全数据，使其学到更具体的危险生物行为相关特征，提示定向采样可能改善特征覆盖。

**阅读价值：**为注意力头功能分析提供多方法交叉验证思路，也为研究者定向寻找安全相关特征提供实验参考。

**证据与限制：**作者明确将结果定位为实验室讨论级的初步发现；尚未充分验证后继头在自然语境中的用途，特征覆盖改善也不等于实际安全防护能力提升。

[原文](https://transformer-circuits.pub/2024/september-update/index.html)
