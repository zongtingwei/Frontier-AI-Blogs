---
article_id: 3f879c37e56a4ee18e67
source_content_hash: 95720ce44e6a2b3c7bbc3c013c746fcd3f4c89d938c7c2b39ecd2f4dc6b9111e
generated_at: '2026-11-16T15:49:14+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 95720ce44e6a2b3c7bbc
source_anchor: Gemini 3.1 Flash Image is a member of the Gemini series of models
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:49:14+00:00'
  source_content_hash: 95720ce44e6a2b3c7bbc3c013c746fcd3f4c89d938c7c2b39ecd2f4dc6b9111e
  reading_scope: full_text
---

# Gemini 3.1 Flash Image 模型卡：多模态图像生成与编辑技术报告

报告介绍 Gemini 3.1 Flash Image，一款基于 Gemini 3 Flash 的原生多模态模型，支持文本、图像、音频和视频输入，输出图像与文本，上下文窗口最高 1M token，输出为 4K token。模型于 2026 年 2 月发布，使用 Google TPU 训练，软件为 JAX 和 ML Pathways，分发渠道包括 Gemini App、Gemini API、Google AI Studio 等。评测采用人类 SxS 对比获取 Elo 分数、专家单侧评分和 AutoRater，基准涵盖 GenAI-Bench 文生图总体偏好与视觉质量、信息图事实性、通用编辑、角色编辑、风格化、多输入编辑及 GenExam 子集。结果显示其文生图总体偏好 Elo 为 1079.0±7.0（Thinking + Text Search + Image Search 配置），高于 Gemini 2.5 Flash Image（942.0±6.0）、Gemini 3 Pro Image（1021.0±5.0）、GPT-Image 1.5（1047.0±5.0）等对比模型；编辑类基准也普遍领先。已知限制包括小字号文本渲染模糊、长段落与页长度文本渲染不佳、角色一致性不完美、涂鸦编辑指令遵循部分失效、偶发空间方位混淆，以及世界知识、3D 推理和事实性仍有限，知识截止日期为 2025 年 1 月。安全方面进行了红队测试、独立信任保证评估和发布前伦理安全审查，前沿安全评估基于 Gemini 3.1 Pro 推断其不太可能达到 Frontier Safety Framework 中的关键能力水平（CCL）。

**阅读价值：**为开发者提供该图像生成模型的输入输出规格、评测方法与分数对比、已知质量限制和安全缓解措施，可用于评估是否适合海报文本渲染、信息图生成、多轮图像编辑等专业图像应用，并了解部署渠道与使用边界。

**证据与限制：**评测分数来自 Google 自报的人类偏好与 AutoRater 评估，评测提示集由官方构建，可能存在选择偏差；前沿安全结论系基于 Gemini 3.1 Pro 的推断而非对该模型的直接 CCL 评测；知识截止为 2025 年 1 月，模型卡内容可能随模型更新而修订。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-1-Flash-Image-Model-Card.pdf)
