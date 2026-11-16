---
article_id: b7bc2f204907ffdf4614
source_content_hash: e252014c3542d364d75aa30b2ee3418af9eb55624b65af0eb0a2bb41c65bc8b0
generated_at: '2026-11-16T15:47:46+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: e252014c3542d364d75a
source_anchor: Imagen 3 is preferred over other state-of-the-art (SOTA) models at
  the time of evaluation
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:47:46+00:00'
  source_content_hash: e252014c3542d364d75aa30b2ee3418af9eb55624b65af0eb0a2bb41c65bc8b0
  reading_scope: full_text
---

# Imagen 3 技术报告：Google 潜在扩散文生图模型的训练与评测

报告介绍 Google 的潜在扩散文生图模型 Imagen 3，默认生成 1024×1024 图像并可 2×/4×/8× 上采样。训练数据经多阶段过滤（去除不安全、AI 生成图像、去重），并用多个 Gemini 模型生成合成标题以提升语言多样性。评测包括人工与自动两部分：人工评测覆盖整体偏好、图文对齐、视觉吸引力、详细图文对齐（DOCCI，平均136词提示）与数值推理（GeckoNum），共收集 366,569 份评分，涉及 3225 名来自71个国籍的评分者。结果表明 Imagen 3 在整体偏好和图文对齐上领先 DALL·E 3、Midjourney v6、SD3、SDXL 1 等模型，在 DOCCI 详细对齐上以 +114 Elo 和 63% 胜率领先第二名，GeckoNum 计数准确率 58.6% 高出 DALL·E 3 12个百分点；视觉吸引力上 Midjourney v6 领先。报告还描述安全策略、公平性评测（感知年龄、性别、Monk 肤色分布）、红队测试与 SynthID 水印等缓解措施，并附2024年12月更新的 Imagen 3-002 评测，其在 GenAI-Bench 三个维度均为最高 Elo。

**阅读价值：**可用于了解文生图模型的系统评测方法（并排比较转 Elo、自动指标与人工评分的一致性验证、公平性与安全评测分层设计），以及 T2I 模型的已知短板（计数、尺度、组合和动作类提示普遍困难）；附 Imagen 3 模型卡，可作为企业模型文档的参考模板。

**证据与限制：**评测基于2024年当时的模型版本与外部模型公开接口（部分用作者发布图像），性能会随后续版本变化，集成到产品后表现可能不同；视觉吸引力一项 Midjourney v6 领先；自动指标 CLIP 被发现不可靠，VQAScore 与 Gecko 在相近模型间区分能力有限；公平性指标基于感知分类器，危险能力评测未发现证据不代表所有攻击向量都被排除；评测结果由 Google 自行组织，属厂商自报。

[原文](https://arxiv.org/pdf/2408.07009)
