---
article_id: 6e854b2979db76555fe3
source_content_hash: c90d6d40aa3456b9bb3c8d09572101d21c81a039c3c99323b208e14c24ac1456
generated_at: '2026-11-16T12:47:21+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: c90d6d40aa3456b9bb3c
source_anchor: Qwen-VL-Max outperforms both GPT-4V from OpenAI and Gemini from Google
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:47:21+00:00'
  source_content_hash: c90d6d40aa3456b9bb3c8d09572101d21c81a039c3c99323b208e14c24ac1456
  reading_scope: full_text
---

# Qwen-VL系列发布：Qwen-VL-Plus与Qwen-VL-Max视觉语言模型

博客介绍了2023年9月开源Qwen-VL后的两个升级版本Qwen-VL-Plus和Qwen-VL-Max，重点提升图像推理、图文细节识别以及对百万像素以上分辨率和任意长宽比图像的支持。官方公布的基准测试显示Qwen-VL-Max在DocVQA达93.1%、MM-Bench-CN达75.1%，并在中文问答与中文文本理解任务上超过GPT-4V和Gemini。博客还展示了名人识别、图像定位、数学解题、表格与文档文本提取等示例。

**阅读价值：**可用于了解当时多模态模型的评测对比结果和实际能力示例，以及通过Huggingface Spaces、通义千问网页端和Dashscope API试用这两个模型的官方渠道。

**证据与限制：**性能数据为官方自报的评测结果，部分对比数字的测试设置（如标注1、2、3的具体条件）未详细说明；模型可通过的链接为发布当时提供的渠道，现状未验证。

[原文](https://qwenlm.github.io/blog/qwen-vl)
