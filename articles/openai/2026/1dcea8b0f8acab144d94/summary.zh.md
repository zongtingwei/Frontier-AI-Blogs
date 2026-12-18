---
article_id: 1dcea8b0f8acab144d94
source_content_hash: a5e12b9376bb278cbd632945481fb46d315fa2a524c8782946cb1adf9b0626ed
generated_at: '2026-12-18T01:55:43+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: a5e12b9376bb278cbd63
source_anchor: reduced image generation latency by up to 50% compared with Images
  2.0
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T01:55:43+00:00'
  source_content_hash: a5e12b9376bb278cbd632945481fb46d315fa2a524c8782946cb1adf9b0626ed
  reading_scope: full_text
---

# ChatGPT Images 2.5 图像模型发布

博客介绍 ChatGPT Images 2.5 的主要改进：细节更清晰、光照和纹理更自然、更好地保留参考照片中的主体、只编辑指定部分、多轮编辑后保持一致性。相比 Images 2.0，生成延迟降低最高 50%。ChatGPT 内新增 Sketch 手绘参考、模板和分享提示词功能；API 推出 GPT‑Image‑2.5 Flare（默认，速度更快）和 GPT‑Image‑2.5 Sunburst（更长生成时间、更精细控制）两个模型。

**阅读价值：**了解新图像模型在参考图转换、精确编辑和多轮修改方面的具体能力边界，以及 Sketch、模板等功能的使用方式；开发者在 API 中可根据速度或精细控制需求在 Flare 与 Sunburst 之间选型。

**证据与限制：**文中能力描述与延迟数据为官方报告，早期客户反馈未附具体数据；安全机制（提示与图像检查、C2PA 元数据、隐形水印）仅作概述，细节见其 system card。

[原文](https://openai.com/index/introducing-chatgpt-images-2-5)
