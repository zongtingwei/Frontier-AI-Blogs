---
article_id: 365b999051a41b2bb6bf
source_content_hash: 38e942429105cd4fbb90f71768abbafc3d22d12aa19a3aeb8c020b2ab4786944
generated_at: '2026-12-19T06:32:43+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 38e942429105cd4fbb90
source_anchor: thinking with images in their chain-of-thought, which is achieved by
  transforming
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:32:42+00:00'
  source_content_hash: 38e942429105cd4fbb90f71768abbafc3d22d12aa19a3aeb8c020b2ab4786944
  reading_scope: full_text
---

# OpenAI o3 与 o4-mini 在思维链中直接推理图像

博客介绍 OpenAI o3 和 o4-mini 首次在思维链中“用图像思考”，模型可对用户上传图像调用裁剪、缩放、旋转等图像处理工具，原生结合视觉与文本推理，不需依赖单独的专用模型。官方报告在 MMMU、MathVista、CharXiv、VLMs are Blind、V* 等多模态基准上超越前代模型，其中 V* 准确率达 95.7%。博客同时列明三项限制：推理链过长、基本感知错误以及多次尝试结果不一致。

**阅读价值：**可用于了解当时视觉推理模型的典型使用场景（如上传习题照片获得分步讲解、截图定位构建错误根因）及多模态基准成绩；文中明确列出的局限可作为评估图像推理模型可靠性的参考清单。

**证据与限制：**模型信息反映2025年4月发布情况，o3 和 o4-mini 已从 ChatGPT 下线并在 API 中弃用；基准成绩为官方自报，且2025年4月16日因系统提示词变更更新过部分结果；示例均由 o3 完成，模型在多模态基准上的表现不等同于实际应用效果。

[原文](https://openai.com/index/thinking-with-images)
