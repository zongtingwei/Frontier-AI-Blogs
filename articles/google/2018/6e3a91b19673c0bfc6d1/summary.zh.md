---
article_id: 6e3a91b19673c0bfc6d1
source_content_hash: efdd787f33f1c6eb76be2ee2f1af8a6e75253f93fbcf4490ae838946faa6b1f8
generated_at: '2026-11-16T11:12:00+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: efdd787f33f1c6eb76be
source_anchor: this approach achieves superior audio classification compared to teacher-student
  supervision
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:00+00:00'
  source_content_hash: efdd787f33f1c6eb76be2ee2f1af8a6e75253f93fbcf4490ae838946faa6b1f8
  reading_scope: full_text
---

# 从无标签视频学习发声物体

研究以音视频对应关系（AVC）的二分类任务从头联合训练视觉和音频网络：AVE-Net对齐两类嵌入，实现语义学习、跨模态检索，并在两项声音分类基准上刷新当时最佳结果。AVOL-Net进一步用多实例学习比较音频嵌入与图像区域描述，无需标签即可定位发声物体，且逐帧处理、不使用运动信息或时间平滑。

**阅读价值：**为利用大量无标签视频开展声音分类、以图搜声或以声搜图及发声目标定位提供可直接参考的自监督架构。

**证据与限制：**结论限于论文中的音视频任务和基准；在强化学习及其他多模态问题中的用途仅为潜在方向，博客未提供相应验证。

[原文](https://deepmind.google/blog/objects-that-sound)
