---
article_id: 724cb3e9025c287db24b
source_content_hash: fe49d073b0b08dad4e3327965f388dc56ddc1c51f1c18b93428567136009324d
generated_at: '2026-11-16T07:27:28+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: fe49d073b0b08dad4e33
source_anchor: Built with a unified multimodal audio-video joint generation architecture,
  Seedance 2.0 supports four input modalities
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:27:28+00:00'
  source_content_hash: fe49d073b0b08dad4e3327965f388dc56ddc1c51f1c18b93428567136009324d
  reading_scope: full_text
---

# Seedance 2.0 视频生成模型官方发布：多模态音视频联合生成

字节跳动 Seed 团队于博客介绍的 2026-02-12 发布 Seedance 2.0，采用统一多模态音视频联合生成架构，支持文本、图像、音频、视频混合输入，可同时输入最多 9 张图、3 段视频和 3 段音频。博客介绍其可生成 15 秒多镜头双声道音视频，支持多主体交互、复杂动作、视频编辑与续写、参考分镜生成等能力，并称在自建评测中于运动稳定性、指令跟随、多模态参考生成等方面处于行业前列。

**阅读价值：**了解该视频生成模型当时宣称的输入模态上限、时长与音频能力，以及官方对复杂运动、编辑、一致性的评测维度和已知不足，可用于评估适用场景。

**证据与限制：**生成质量与 SOTA 表述为官方自述及自建专家评测结果，含未量化指标；博客承认在细节稳定性、超写实、音频失真、多主体一致性、文字渲染等方面仍需改进。人物参考需身份验证或授权。

[原文](https://seed.bytedance.com/en/blog/seedance-2-0-official-launch)
