---
article_id: 62ebbe7c2968cb254c22
source_content_hash: b35238be10c6f4583059724708a954e65851054ae4fec8f0d8184e77e6b0c20b
generated_at: '2026-11-13T08:09:46+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 166abda55496cc
source_anchor: We propose a mitigation strategy which introduces a small set of designated
  shared features
validation: schema, Chinese text, exact source anchor, source version
---

# Crosscoder 模型差异分析的新观察

这份研究更新发现，Crosscoder 提取的模型专属特征往往更高频且多义；玩具模型提示，有限特征容量下，共享特征竞争优势可能迫使专属特征承载更多信息。作者通过指定少量低稀疏惩罚的共享特征缓解竞争，并在基础与微调模型、普通助手与潜伏智能体的比较中提取出更易解释的专属特征，但专属特征数量对称的原因尚未完全厘清。

**阅读价值：**为模型差异分析提供损失函数调整参考，也提醒研究者区分专属特征的多义性、激活频率与真正的行为差异。

**证据与限制：**属于初步研究，验证集中于特定模型对和合成设置；可解释特征对应预期行为，不足以证明捕获了真实计算机制差异，更不能直接证明具备可靠的安全检测能力。

[原文](https://transformer-circuits.pub/2025/crosscoder-diffing-update/index.html)
