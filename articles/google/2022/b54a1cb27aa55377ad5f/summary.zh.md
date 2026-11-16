---
article_id: b54a1cb27aa55377ad5f
source_content_hash: 6cf2ee174b20ea55e4ef412e582f1b9eb6a6d8918b80b8886a10e9991d173b58
generated_at: '2026-11-16T15:44:09+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 6cf2ee174b20ea55e4ef
source_anchor: we worked with 12 teams in a large technology company to create 22
  Data Cards
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:44:09+00:00'
  source_content_hash: 6cf2ee174b20ea55e4ef412e582f1b9eb6a6d8918b80b8886a10e9991d173b58
  reading_scope: full_text
---

# Data Cards：面向负责任 AI 的数据集透明文档框架报告

报告提出 Data Cards，一种以人为中心、结构化的 ML 数据集透明文档框架，记录数据集来源、采集与标注方法、预期用途、公平性评估及塑造数据的隐性决策等关键事实。作者在一个大型科技公司历时 24 个月，与 12 个团队合作创建了 22 份覆盖图像、语言、表格、视频、音频等模态的数据卡，并通过 191 人的 MaxDiff 调查、30 位专家研究和 9 人外部焦点小组确定信息需求与透明度特征。报告提出了灵活、模块化、可扩展、可访问、内容无关五项设计原则，telescopes/periscopes/microscopes 三层提问框架，OFTEn（Origins、Factuals、Transformations、Experience、n=1）生命周期知识框架，以及用于评估文档的五个维度（如 Accountability、Utility、Quality）。两个案例研究显示，编写 Data Card 促使团队发现数据设计问题，例如约 40% 的感知年龄段标签为 unknown 的原因（30% 的边界框面积不足图像的 1%），并厘清了性别标注定义。

**阅读价值：**可为组织建立数据集文档流程提供可操作的模板结构、提问分层方法和评估维度；OFTEn 框架可帮助系统性审查数据集生命周期各阶段（如同意条款、隐私、公平性）的文档完整性；案例研究展示了文档过程如何反哺数据质量改进。

**证据与限制：**结论基于单一公司内部 24 个月的定性研究与两个案例，效果证据主要为定性和轶事性；模板用 Google Docs 实现导致迭代时模板碎片化、无法自动化；数据卡质量依赖编写者的严谨程度；量化评估其真实价值需更广泛的行业采用，尚属待验证方向。

[原文](https://arxiv.org/pdf/2204.01075)
