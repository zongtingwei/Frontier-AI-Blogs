---
article_id: baba0db4d35837001f06
source_content_hash: fd8148376a20f17fb9c4dd086b73eadb9fa789b910bf202680e4a43a19fad783
generated_at: '2026-11-16T15:47:44+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: fd8148376a20f17fb9c4
source_anchor: we propose Data Cards for fostering transparent, purposeful and
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:47:43+00:00'
  source_content_hash: fd8148376a20f17fb9c4dd086b73eadb9fa789b910bf202680e4a43a19fad783
  reading_scope: full_text
---

# Data Cards：面向负责任 AI 的数据集透明化文档框架（NeurIPS 2021 立场报告）

这份由 Google Research 作者撰写、发表于 NeurIPS 2021 的立场报告提出 Data Cards——一种结构化的数据集文档框架，用于在数据集全生命周期中记录其来源、收集与标注方法、预期用途、公平性评估及相关决策。报告历经约二十四个月的内部与外部研究（焦点小组、工作坊、调研），区分了 Producer、Agent、User 三类利益相关者，并提出灵活、模块化、可扩展、可访问、内容无关等设计原则：内容以区块、行、分节组织，按列由浅入深呈现信息。报告以两个案例说明实践效果：一是基于 Open Images 的计算机视觉公平性数据集（约 100,000 个边界框、30,000 张图像，标注感知性别与年龄段），Data Card 帮助发现专家间标注标准分歧；二是源自 Wikipedia 的多地理分布翻译数据集（138 个实例，英译西语/德语，用于评估长文本翻译的性别准确性），撰写过程约 20 小时，促使团队就“感知性别”标签达成一致定义。报告指出，在数据集创建过程中同步撰写 Data Card 比事后补写更有效，并承认用 Google Docs 作模板存在字段碎片化、无法自动化等限制。

**阅读价值：**可据此了解如何设计数据集透明化文档：报告给出的设计原则、利益相关者分类（Producer/Agent/User）和三列信息分层结构，可直接用于规划 ML 数据集的文档模板与撰写流程；附录中的两份完整 Data Card 示例（MIAP 视觉公平性数据集、Translated Wikipedia Biographies 翻译数据集）可作为具体范本参考。

**证据与限制：**这是一篇立场论文（position paper），基于 Google 内部两个案例研究，结论为作者团队的组织观察，而非系统性实证评测；模板以 Google Docs 实现，存在字段碎片化、无法自动化应答等报告自述的局限；作者建议在数据集设计阶段即撰写 Data Card 属于经验性建议，其量化价值评估尚待更广泛的行业采用验证。

[原文](https://www.datacentricai.org/neurips21/papers/112_CameraReady_Data_Cards.pdf)
