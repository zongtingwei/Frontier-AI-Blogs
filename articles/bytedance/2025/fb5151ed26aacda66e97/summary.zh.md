---
article_id: fb5151ed26aacda66e97
source_content_hash: 80c4b84bf854bef647eced70b512f36094b9c8e2c3f7f1f14e0f1bf7b6e9a125
generated_at: '2026-12-16T04:23:52+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 80c4b84bf854bef647ec
source_anchor: "Shot2Story with detailed shot-level captions,\n                  \
  \                                   comprehensive video summaries and question-answering\
  \ pairs"
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:23:51+00:00'
  source_content_hash: 80c4b84bf854bef647eced70b512f36094b9c8e2c3f7f1f14e0f1bf7b6e9a125
  reading_scope: full_text
---

# Shot2Story：多镜头视频综合理解基准报告

报告介绍ICLR 2025论文提出的Shot2Story基准，包含42,958个10至40秒的多镜头短视频（平均4.4个镜头），视频来自HD-VILA-100M并经TransNetV2切分镜头、CLIP相似度和静态内容过滤筛选。每个镜头由人工标注视觉描述和口播叙述描述，其中超过80%的视觉描述经人工修正；再用GPT-4根据镜头描述生成约218.3词的视频级摘要并经人工校正（超过40%被修正）。基于摘要标注三类QA问题（时序相关、多镜头整体理解、音频相关），形成4905个验证和6465个测试QA对。基线模型基于冻结视觉编码器加LLM（MiniGPT-4、VideoChat2变体），实验显示ASR文本对视听联合理解关键，按镜头结构输入优于整体处理；VideoChat2-SUM-shot在Shot2Story-QA上得40.5分，明显高于Video-LLaVA等视频VLM（约14分左右）。生成的摘要用于零样本文本式视频QA，在MSRVTT-QA和ActivityNet-QA上达到与多个经过指令微调模型相当的水平。

**阅读价值：**可用于多镜头视频理解、视听联合建模和视频摘要研究：提供人工校验的镜头级双通道标注（视觉+叙述）、长摘要和分类型QA基准；其摘要转文本QA的零样本做法可作为无需视频指令微调的评测参考；实验结论（ASR重要性、镜头结构输入的优势）可指导视频LLM输入设计。

**证据与限制：**视频主要来自HD-VILA-100M、偏重人类活动和与视觉相关的音频内容，摘要由LLM生成后人工校正，可能遗漏细节并偏向突出性事件；90K补充摘要训练数据未经人工校验；摘要质量指标（如CIDEr仅8.6-9.0）显示生成摘要仍有较多错误，QA准确性受摘要幻觉影响；结论限于该数据集覆盖的场景与时长。

[原文](https://arxiv.org/pdf/2312.10300)
