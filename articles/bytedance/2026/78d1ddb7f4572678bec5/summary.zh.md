---
article_id: 78d1ddb7f4572678bec5
source_content_hash: 37ba7e54df250b1c85dc3bc9c5c6a2afcf53e208533178828ba09d4c7c94d5ee
generated_at: '2026-11-16T07:18:37+00:00'
language: zh-CN
method: api_reading
generator: authorized logged-in Codex CLI
batch_id: 37ba7e54df250b1c85dc
source_anchor: Seedance 2.5 extends single-pass video generation from 15 to 30 seconds
  and further strengthens
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:18:37+00:00'
  source_content_hash: 37ba7e54df250b1c85dc3bc9c5c6a2afcf53e208533178828ba09d4c7c94d5ee
  reading_scope: full_text
---

# Seedance 2.5：30秒音视频生成、多模态参考与时间戳编辑

博客介绍，Seedance 2.5沿用统一多模态音视频联合生成架构，将单次生成时长从15秒扩展至30秒，并支持多轮续接；官方称其改善了长视频的角色一致性、镜头衔接和音画同步。单次参考输入上限为30张图片、10段视频和10段音频，还可利用无纹理三维模型约束构图、动作路径与运镜。编辑功能支持按时间戳控制或修改局部内容，并增强绿幕背景替换、视角调整及参考素材驱动的编辑。

**阅读价值：**可作为影视与广告视频制作流程的功能参考：利用三维白模预设走位和镜头，以多模态素材约束角色与场景，再通过时间戳修改指定片段；文中的提示词示例可用于设计试用任务。

**证据与限制：**能力与质量提升主要依据官方描述及示例，未提供量化基准、独立评测或效率对照。官方承认复杂动作的物理合理性及多主体交互场景的稳定性仍需改善；教育、机器人训练和自动驾驶等应用描述未附学习效果或下游系统性能验证。

[原文](https://seed.bytedance.com/en/blog/one-take-creation-flexible-referencing-introducing-seedance-2-5)
