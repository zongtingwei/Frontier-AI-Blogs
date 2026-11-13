---
article_id: c97935a9aa6c57cc27a5
source_content_hash: 3c13a375956cbf6e8f2ca28d4e96839ce11708e1bb66de91e536ee4b2df7e5be
generated_at: '2026-11-13T15:09:22+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 3c13a375956cbf6e8f2c
source_anchor: the red-teamers were unable to reidentify any users or find any violation
  of our threat model
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:09:22+00:00'
  source_content_hash: 3c13a375956cbf6e8f2ca28d4e96839ce11708e1bb66de91e536ee4b2df7e5be
---

# Anthropic Insights 外部研究合作附录：流程、隐私审计与威胁模型

报告是《Enabling independent research on how people use Claude》的附录，补充 Anthropic Insights 外部研究试点细节。Anthropic 社会影响团队与 Stanford、Oxford 两个实验室及 METR 合作，2026年2月启动；研究问题与设计由合作方主导，Anthropic 仅在隐私、保密信息与研究准确性方面有审核权。工具由 Claude 阅读对话样本并按研究者设定的 facet（问题）作答，开放式答案按相似度聚类，选择题与数值题直接统计。三个 run 分别使用约25万条 Claude.ai 对话（Stanford、Oxford）和约25万条 Claude Code 对话（METR），均取自2026年4-5月窗口的 Free/Pro/Max 用户，不含 Team、Enterprise 或 API 数据；配置先在公开的 WildChat 数据上验证。审核后，Stanford 被删减1.9%的聚类（占4.28%对话）、Oxford 3.33%（占3.85%）、METR 1.8%（占2.96%），主要涉及描述绕过安全防护的内容，具体输出已在 HuggingFace 发布。隐私方面，外部研究者从不接触原始对话，Imperial College London 的隐私红队获两周时间和1000美元 Claude 额度，未能重新识别任何用户，但发现聚类描述可能携带广泛使用工具的独特措辞（如链接到某开源项目），报告计划提高聚类最小用户数并改进描述生成。附录还给出隐私威胁模型（基于 EDPB 匿名化三标准和 UK ICO “motivated intruder”，涵盖身份关联、属性披露、小群体与组织披露），并发布聚类解读指南：强制分类会夸大问题、聚类描述偏重最令人担忧的对话、约3%对话与其所属聚类不符、约10%对话跨多主题，不建议把聚类当作危害流行度的精确测量。

**阅读价值：**为使用已发布 Anthropic Insights 数据的研究者提供官方流程与解读依据：了解数据抽样范围与删减比例、复用隐私威胁模型评估类似数据发布，以及按指南避免把聚类误读为精确统计（如为 facet 加“无问题”选项、用分类器测流行度再用聚类做定性理解）。

**证据与限制：**所有结果基于2026年4-5月单一窗口、Free/Pro/Max 消费级用户样本，不涉及 Team/Enterprise/API 数据；聚类描述是 Claude 生成的解释而非客观测量，原论文约3%的准确率仅针对主题类 facet，不适用于模型行为或情感类 facet；红队未发现违反威胁模型的情况不等于绝对匿名，且威胁模型不覆盖 Anthropic 对用户数据的一般处理和基础设施安全；报告中计划中的改进（提高最小聚类人数等）尚未实施。

[原文](https://www-cdn.anthropic.com/files/4zrzovbb/website/37b4cdc86d875d5bdfa7667782a2a7a4fecf1740.pdf)
