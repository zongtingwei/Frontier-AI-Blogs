---
article_id: f14c51ae873c7721b098
source_content_hash: e4bf1245daf8c8af8c972ecdb6804acc6a6d0f670ad24680cced74e5b4ee6812
generated_at: '2026-12-18T01:57:05+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: e4bf1245daf8c8af8c97
source_anchor: creates images from text captions for a wide range of concepts expressible
  in natural language
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T01:57:05+00:00'
  source_content_hash: e4bf1245daf8c8af8c972ecdb6804acc6a6d0f670ad24680cced74e5b4ee6812
  reading_scope: full_text
---

# DALL·E：根据文本描述生成图像的介绍页

博客介绍 DALL·E，一个 120 亿参数的 GPT-3 版本，基于文本-图像对数据集训练，可从自然语言描述生成图像。它把文本和图像作为单一 token 流自回归建模，展示的能力包括控制物体属性与空间关系、调整视角与三维风格、渲染文字、组合不相关概念以及零样本视觉推理等。博客同时指出，当物体数量增多时其成功率明显下降，且对措辞变化较脆弱。

**阅读价值：**了解当时文本生成图像模型的架构设计（decoder-only transformer、离散 VAE 压缩、CLIP 重排序）与能力边界，适合研究文生图模型的读者参考展示样例与评测方式。

**证据与限制：**为介绍页性质内容，未给出定量评测结果；展示样例经过 CLIP 从 512 个样本中重排序取前 32 个，且博客承认多物体场景成功率随物体数增加急剧下降；官方未提供该模型当时是否公开可用的说明。

[原文](https://openai.com/index/dall-e)
