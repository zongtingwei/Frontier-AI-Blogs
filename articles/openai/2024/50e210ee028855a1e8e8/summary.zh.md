---
article_id: 50e210ee028855a1e8e8
source_content_hash: ff0228a49077ce8f99ffed6429f1dcc34b77680b5b871a39e23854e037749d43
generated_at: '2026-12-23T01:40:00+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ff0228a49077ce8f99ff
source_anchor: It correctly identified ~98% of DALL·E 3 images and less than ~0.5%
  of non-AI generated images were incorrectly tagged as being from DALL·E 3.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:40:00+00:00'
  source_content_hash: ff0228a49077ce8f99ffed6429f1dcc34b77680b5b871a39e23854e037749d43
  reading_scope: full_text
---

# OpenAI介绍内容来源追溯工具并加入C2PA steering委员会

博客介绍OpenAI在内容来源验证方面的两项举措：加入C2PA（Coalition for Content Provenance and Authenticity）指导委员会，并为研究人员开放DALL·E 3图像检测分类器的测试申请。自2024年起，DALL·E 3在ChatGPT和API中生成及编辑的图像均加入C2PA元数据，编辑后凭证会更新以反映修改。内部测试显示分类器正确识别约98%的DALL·E 3图像，约0.5%的非AI图像被误标；对压缩、裁剪等常见修改影响较小，但区分其他AI模型图像时性能较低，误标约5-10%。博客还提到文本水印在翻译、改写等全局篡改下易被绕过，可能对非英语母语者造成污名化影响，metadata因加密签名无误报而更有前景；Voice Engine已加入音频水印，并与Microsoft设立200万美元社会韧性基金。

**阅读价值：**了解图像检测分类器的具体准确率数据和适用限制，可用于评估AI生成内容检测工具的实际效果；C2PA元数据的编辑追踪机制可作为数字内容来源验证的参考方案。

**证据与限制：**准确率数据来自OpenAI内部测试的早期版本，非独立验证；分类器对其他AI模型生成图像的识别能力较低；水印和元数据方案仍处研究阶段，用户仍可移除信息或创建无溯源内容的欺骗性内容；音频水印所在的Voice Engine当时仅处于有限研究预览阶段。

[原文](https://openai.com/index/understanding-the-source-of-what-we-see-and-hear-online)
