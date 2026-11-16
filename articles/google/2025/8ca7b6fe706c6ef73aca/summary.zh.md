---
article_id: 8ca7b6fe706c6ef73aca
source_content_hash: bc7f7ab0d05b61719c3c2591f46c96787b33b71d69289ef52dc1ab8ee89022c2
generated_at: '2026-11-16T11:13:00+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: bc7f7ab0d05b61719c3c
source_anchor: Producing Gemma Scope 2 involved storing approximately 110 Petabytes
  of data
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:13:00+00:00'
  source_content_hash: bc7f7ab0d05b61719c3c2591f46c96787b33b71d69289ef52dc1ab8ee89022c2
  reading_scope: full_text
---

# Gemma Scope 2开放Gemma 3可解释性工具

博客介绍当时开放Gemma Scope 2，覆盖Gemma 3从270M到27B的全部尺寸，以稀疏自编码器、转码器及skip-transcoder和cross-layer transcoder分析各层计算，并针对聊天版本研究越狱、拒答和思维链忠实性。工具采用Matryoshka训练，制作过程约存储110PB数据、训练参数总量超过1万亿。官方希望其用于定位复杂行为、审计智能体及开发安全干预。

**阅读价值：**为研究Gemma 3内部概念、多步计算及外显推理与内部状态差异提供分层工具，可辅助复现行为分析、调试和针对性安全实验。

**证据与限制：**工具仅覆盖Gemma 3，且未在文中提到的27B C2S-Scale模型上训练；提供可解释性不等于已能可靠防止越狱、幻觉、谄媚或智能体风险。

[原文](https://deepmind.google/blog/gemma-scope-2-helping-the-ai-safety-community-deepen-understanding-of-complex-language-model-behavior)
