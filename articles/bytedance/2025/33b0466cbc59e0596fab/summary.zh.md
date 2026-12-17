---
article_id: 33b0466cbc59e0596fab
source_content_hash: 3abd92abe2cff63f0d2d2dd2fb6143a1d29458419da692ed9151c757a43d37e9
generated_at: '2026-12-16T12:54:02+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 3abd92abe2cff63f0d2d
source_anchor: Seed GR-3 is a new vision-language-action (VLA) model provided by ByteDance
  Seed
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T12:54:02+00:00'
  source_content_hash: 3abd92abe2cff63f0d2d2dd2fb6143a1d29458419da692ed9151c757a43d37e9
  reading_scope: full_text
---

# GR-3：面向泛化与长程操作的通用机器人模型

GR-3是4B视觉—语言—动作模型，以MoT整合视觉语言与DiT动作生成，联合网络视觉语言、VR人类轨迹和遥操作机器人轨迹训练，并驱动22自由度ByteMini。官方实验中，基础抓取指令遵循率/成功率为98.1%/96.3%，未见物体成功率比π0高17.8%；餐桌清理平均进度超过95%，挂衣任务为86.7%。

**阅读价值：**为VLA架构、三类数据协同训练、少量VR轨迹适配新物体，以及长程和双臂柔性物体任务评测提供具体方案。

**证据与限制：**结果来自团队在指定物体、环境和任务中的受控实验，不等于开放家居环境的长期可靠性。官方承认模型仍会误解含新概念或物体的未见指令、难抓未见形状，并可能因物体滑落等分布外情况停滞。

[原文](https://seed.bytedance.com/en/blog/seed-research-gr-3-released-a-generalist-robot-model-for-generalization-long-horizon-tasks-and-bi-manual-deformable-object-manipulation)
