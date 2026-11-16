---
article_id: 740aa8b36f962c482d6b
source_content_hash: 91ad2eb7dbba8724160398b824fea4de712ece1d7e71a867fe491ae7da1677f7
generated_at: '2026-11-16T12:47:13+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 91ad2eb7dbba87241603
source_anchor: a new model, Qwen VLo, a unified multimodal understanding and generation
  model
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:47:12+00:00'
  source_content_hash: 91ad2eb7dbba8724160398b824fea4de712ece1d7e71a867fe491ae7da1677f7
  reading_scope: full_text
---

# Qwen VLo：统一的图像理解与生成预览版

博客介绍 Qwen VLo 预览版，一个统一的多模态理解与生成模型，可通过 Qwen Chat 使用。它采用从左到右、自上而下的渐进式生成机制，支持开放式指令编辑（风格迁移、改背景、编辑文字、物体增删）、检测/分割/边缘图生成、动态分辨率与任意长宽比（4:1、1:3 极端比例功能当时未正式上线），以及中英多语言指令和多图输入（当时未正式上线）。博客也明确指出预览版存在不准确、与原图不一致、不遵循指令等局限。

**阅读价值：**可用于了解统一理解-生成模型如何通过编辑指令完成感知类任务（分割、边缘检测）及海报等复杂组合生成；渐进式生成机制说明适合需要精细控制的文字密集型图像任务。

**证据与限制：**为预览版，官方自认生成可能不准确、不稳定；多图输入与极端长宽比功能当时尚未正式发布，示例图为定性展示。

[原文](https://qwenlm.github.io/blog/qwen-vlo)
