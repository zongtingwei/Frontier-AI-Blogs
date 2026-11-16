---
article_id: a7cf7b5743bc41152d85
source_content_hash: 80881ac4c654e3df9aef23513ce63033808346a1290996898f8f3c8829e3d554
generated_at: '2026-11-16T12:48:34+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 80881ac4c654e3df9aef
source_anchor: reducing errors about 40x compared to without it
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:48:34+00:00'
  source_content_hash: 80881ac4c654e3df9aef23513ce63033808346a1290996898f8f3c8829e3d554
  reading_scope: full_text
---

# Google量子计算突破：在Willow处理器上实证“魔法态培育”

博客介绍Google Quantum AI在Willow处理器上首次实验验证“魔法态培育”（magic state cultivation）：通过向芯片小区域注入噪声态并运行协调测量过滤错误，培育出极低错误的量子态，相比未培育状态错误降低约40倍，T态逻辑保真度达99.99%，成果发表于Science。团队还需解决实验中电气设备漂移和温度变化噪声干扰基准的问题，发明了以培育本身作为测量工具的新基准技术，并展示了距离3色码到距离5表面码的态移植。博客指出魔法态制备此前可能占用量子计算机高达95%的容量，是通往实用化的重要瓶颈。

**阅读价值：**了解量子计算“魔法态”瓶颈的原理、培育协议的实验细节及色码/表面码移植方案，适合量子纠错研究者和工程团队参考。

**证据与限制：**40倍错误降低和99.99%保真度仅来自Willow处理器上的该实验设置；博客明确表示仍需更大规模演示才能用于实用量子计算，多个技术挑战尚待解决。

[原文](https://blog.google/innovation-and-ai/models-and-research/quantum-computing/magic-state-cultivation-quantum-computing)
