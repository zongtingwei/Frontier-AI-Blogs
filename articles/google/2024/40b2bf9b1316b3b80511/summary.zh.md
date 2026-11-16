---
article_id: 40b2bf9b1316b3b80511
source_content_hash: eba75f36a9f9c6e25352978a9be1226664bd94800d3a787297692e645b3bd48a
generated_at: '2026-11-16T12:48:18+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: eba75f36a9f9c6e25352
source_anchor: it might generate images that differ from your expectations. For example,
  the generated subject
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:48:17+00:00'
  source_content_hash: eba75f36a9f9c6e25352978a9be1226664bd94800d3a787297692e645b3bd48a
  reading_scope: full_text
---

# Whisk：用图像而非文字提示进行视觉创作与混搭

博客介绍Google Labs在美国上线的生成式AI实验Whisk：用户拖入三张图像分别代表主体、场景和风格，系统用Gemini自动生成详细图像描述，再输入Imagen 3生成新图像，捕捉主体本质而非精确复刻。由于只提取少量关键特征，生成结果可能与预期不同（如身高、发型、肤色等），用户可随时查看并编辑底层提示词。该工具定位为快速视觉探索而非像素级编辑器。

**阅读价值：**适合想了解图像提示（prompting with images）工作原理与适用场景的创作者；可据其提示词编辑功能规避主体特征偏差。

**证据与限制：**当时仅在美国可用；生成结果不保证还原主体细节，博客明确说明其定位是创意探索而非精确图像编辑。

[原文](https://blog.google/innovation-and-ai/models-and-research/google-labs/whisk)
