---
article_id: c186b718457bdb3d0684
source_content_hash: 5552155ce8a12c8139536880dacedf2bf148b832504eb240e00ac1095a6adfdc
generated_at: '2026-11-16T11:12:39+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 5552155ce8a12c813953
source_anchor: Our model, and models from past work, both benefit substantially from
  both of these sources of supervision
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:39+00:00'
  source_content_hash: 5552155ce8a12c8139536880dacedf2bf148b832504eb240e00ac1095a6adfdc
  reading_scope: full_text
---

# 利用 narration 与任务规律弱监督分割视频动作

研究在YouTube的CrossTask教学视频上探索无需动作段标注的分割，数据涵盖烹饪、家具组装等日常任务。其灵活的无监督模型可选择性利用 narration 转写和跨视频任务结构规律这两类带噪弱监督；博客报告，该模型及既有模型均因两类监督显著受益，即使已使用先进神经动作与物体分类器的丰富特征，生成式视频特征模型通常也优于判别式模型。

**阅读价值：**动作为视频编目、检索及定位片段提供时间结构；该研究为缺少昂贵动作段标注时如何结合语言和任务先验提供参考。

**证据与限制：**证据限于自然但带噪的CrossTask教学视频，弱监督并非精确动作边界；博客未列量化结果，“通常更好”也不保证在其他视频领域成立。

[原文](https://deepmind.google/blog/learning-to-segment-actions-from-observation-and-narration)
