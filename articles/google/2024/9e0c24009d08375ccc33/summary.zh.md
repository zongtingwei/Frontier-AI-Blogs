---
article_id: 9e0c24009d08375ccc33
source_content_hash: f516e21cd909c6b7629e68cdf57f9e213adbaf13b276b89abd708ee6d951a409
generated_at: '2026-11-16T11:06:09+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: f516e21cd909c6b7629e
source_anchor: Genie 2 can generate consistent worlds for up to a minute, with the
  majority of examples shown lasting
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:06:09+00:00'
  source_content_hash: f516e21cd909c6b7629e68cdf57f9e213adbaf13b276b89abd708ee6d951a409
  reading_scope: full_text
---

# Genie 2：可生成动作可控 3D 交互世界的基础世界模型

博客介绍 Genie 2，一个自回归潜在扩散世界模型，在大型视频数据集上训练，可从单张图片提示（如 Imagen 3 生成的图像或真实照片）生成可用键盘鼠标操控、可玩的 3D 环境。模型展现出涌现能力：动作控制、反事实轨迹生成、长时程记忆（记住视野外的场景）、对象交互、角色动画、NPC 行为、物理与光照效果等，可维持一致世界最长约一分钟，多数示例为 10–20 秒。博客还展示用其快速原型化交互环境，并在其合成的新环境中测试 SIMA 智能体执行开门等指令。

**阅读价值：**了解基础世界模型的技术架构（自编码器、因果掩码 transformer 动力学模型、classifier-free guidance）、Genie 2 的能力与限制（一致性时长、质量与实时性权衡），以及用它生成训练与评估环境、辅助 SIMA 智能体测试的用法。

**证据与限制：**研究处于早期，博客承认智能体与环境生成能力均有较大改进空间；多数示例仅维持 10-20 秒一致性；蒸馏实时版本质量有所下降；博客展示为定性演示，未提供系统性基准数据。

[原文](https://deepmind.google/blog/genie-2-a-large-scale-foundation-world-model)
