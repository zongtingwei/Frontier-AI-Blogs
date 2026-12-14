---
article_id: a52e9d71e445a46231be
source_content_hash: 34583ffe5027c692e4785e3c4ce078a8d4153ef236ed0c875291a6731642006d
generated_at: '2026-12-14T12:40:14+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 34583ffe5027c692e478
source_anchor: Claude (Mythos Preview and Opus 4.8) designed protein binders against
  15 targets, and succeeded against 14 of them.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-14T12:40:14+00:00'
  source_content_hash: 34583ffe5027c692e4785e3c4ce078a8d4153ef236ed0c875291a6731642006d
  reading_scope: full_text
---

# 博客介绍：Claude 加速蛋白质设计与分析化学的两组实验结果

博客介绍 Anthropic 的两组实验。第一组中，Mythos Preview 和 Opus 4.8 在 Claude Science 中自主设计针对 15 个靶点的蛋白 minibinder，14 个靶点获得成功；多靶点模式下两者命中率分别为 26.7% 和 22.6%，Mythos Preview 单靶点模式达 35.1%，高于当前典型的 10-15%；由 Adaptyv Bio 和 Twist Bioscience 独立进行湿实验验证，共得到 354 个确认结合剂。第二组中，Claude Opus 5 仅凭合同实验室的原始 NMR 和 LC-MS 文件及两句提示，分别在 23 和 19 分钟内完成分析，氢计数与实验室结果相差不超过 0.08 ¹H，纯度为 96.4% 对实验室的 96.33%。

**阅读价值：**可用于了解 AI 模型在从头蛋白结合剂设计和常规化学分析（NMR/LC-MS 数据解读）中的实际表现、实验设置、计算资源规模（如每靶点最多 2,500 H100 小时）以及公开的提示词和数据集位置；化学部分还给出了可自行尝试的具体操作方式。

**证据与限制：**结果为官方自报，湿实验验证来自第三方实验室但后续仍需更广泛的表征来确认命中率与亲和力；针对 MBP 的 90 个设计无一确认结合；蛋白 minibinder 并非标准药物形式，高亲和结合剂只是药物开发的第一步；TNFα 上 Opus 4.8 成功而 Mythos Preview 失败的原因不明。

[原文](https://www.anthropic.com/research/Claude-accelerates-protein-design)
