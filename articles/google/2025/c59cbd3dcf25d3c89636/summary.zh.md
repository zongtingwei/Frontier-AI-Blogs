---
article_id: c59cbd3dcf25d3c89636
source_content_hash: 04bea4ba87918f827a9397c37129a1c4bcd3df1360338363ae00a80fbcd31170
generated_at: '2026-11-16T11:26:49+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 04bea4ba87918f827a93
source_anchor: Each video is generated based on the final second of your previous
  clip
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:26:48+00:00'
  source_content_hash: 04bea4ba87918f827a9397c37129a1c4bcd3df1360338363ae00a80fbcd31170
  reading_scope: full_text
---

# Veo 3.1 为 Flow 增加音频生成与更细的视频编辑控制

博客发布 Veo 3.1，并介绍 Flow 的音频与编辑更新：多参考图生成、首尾帧衔接和视频延长功能开始支持生成音频，官方称模型改善了提示遵循和图生视频的视听质量。Extend 根据前一片段最后一秒续接，可构成一分钟或更长镜头；Insert 可添加元素并处理阴影和光照，物体移除仍待推出，模型当时也通过 Gemini API、Vertex AI 和 Gemini 应用提供。

**阅读价值：**可据此选择参考图控制、首尾帧过渡、长镜头续接或局部插入流程，并了解当时面向开发者和企业的视频生成入口。

**证据与限制：**相关音频功能被明确标为实验性；本文未提供比较评测的具体数值或方法。物体移除尚未上线，续接依赖前片段最后一秒，文中称其尤其适合较长的环境交代镜头。

[原文](https://blog.google/innovation-and-ai/products/veo-updates-flow)
