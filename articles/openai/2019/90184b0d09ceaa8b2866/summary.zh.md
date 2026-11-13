---
article_id: 90184b0d09ceaa8b2866
source_content_hash: 35ad836fc46f665808e7af2a720b3d70636e01b4d683c9d5b343f5fb06b60549
generated_at: '2026-11-13T07:49:57+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: c3934a80f929b6
source_anchor: We’ve created a three-step method to assess how well a model performs
  against a new held-out type of distortion.
validation: schema, Chinese text, exact source anchor, source version
---

# 测试模型对未预见对抗攻击的鲁棒性

文章提出评估未预见攻击的方法及 UAR 指标，将模型对某种攻击的鲁棒性与预先了解该攻击的对抗训练防御进行比较。方法强调留出不同于训练的扰动类型，并在经过校准的多种扰动强度下测试。实验显示，针对已知扰动获得的防御能力未必迁移，甚至可能削弱其他攻击下的表现；作者因此建议扩大攻击类型，而非只测试常见范数扰动。

**阅读价值：**为对抗防御评测提供具体框架：留出攻击类型、校准强度范围并设置知情防御参照，减少单一测试带来的安全错觉。

**证据与限制：**UAR 是相对于参考防御的指标，接近 100 不代表绝对安全；结论依赖所测攻击与强度范围，无法覆盖所有真实攻击。

[原文](https://openai.com/index/testing-robustness)
