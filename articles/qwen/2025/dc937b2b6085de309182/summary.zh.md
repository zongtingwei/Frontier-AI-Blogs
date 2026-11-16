---
article_id: dc937b2b6085de309182
source_content_hash: 150d5a933cf45befb93bebeb61372f337c62fa30342ccee2f601b99083ca96e8
generated_at: '2026-11-16T08:43:39+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 150d5a933cf45befb93b
source_anchor: mitigate image drift, improved character consistency，integrated LoRA
  capabilities
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:43:39+00:00'
  source_content_hash: 150d5a933cf45befb93bebeb61372f337c62fa30342ccee2f601b99083ca96e8
  reading_scope: full_text
---

# Qwen-Image-Edit-2511 图像编辑模型一致性改进介绍

博客介绍 Qwen-Image-Edit-2511，是 Qwen-Image-Edit-2509 的增强版本，重点改进编辑一致性，包括缓解图像漂移、提升单人与多人合影中的角色一致性，可将两张人物图高保真融合为合照。此外内置部分社区 LoRA（如光照增强、视角生成）、支持工业产品批量设计与部件材质替换，并强化几何推理（如生成辅助构造线）。模型可通过 Qwen Chat 在线使用或经 ModelScope 本地部署，博客称本地部署效果最佳。

**阅读价值：**了解该版本相对 2509 的具体改进点；需要人物一致性、多人合影合成、光照控制、视角生成、工业设计图生成或标注辅助线的图像编辑任务可据此选择模型与部署方式。

**证据与限制：**内容为官方发布介绍，效果展示以示例图片为主，未提供量化评测数据；在线版本为提速做了优化，与本地部署效果可能存在差异。

[原文](https://qwen.ai/blog?id=qwen-image-edit-2511)
