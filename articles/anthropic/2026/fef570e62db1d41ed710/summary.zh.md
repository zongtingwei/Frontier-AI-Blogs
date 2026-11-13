---
article_id: fef570e62db1d41ed710
source_content_hash: 56b99c36d09181188be7b482a254dcbef0e73b6052ed38a9f8e96dfdcc1b35b3
generated_at: '2026-11-13T15:28:25+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 56b99c36d09181188be7
source_anchor: We show that large language models can be used to perform
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:28:25+00:00'
  source_content_hash: 56b99c36d09181188be7b482a254dcbef0e73b6052ed38a9f8e96dfdcc1b35b3
---

# 大语言模型规模化在线去匿名化：跨平台与跨时间身份关联评估

报告评估大语言模型利用非结构化公开文本关联匿名账号与真实身份的能力，并提出包含特征提取、语义检索、候选推理及置信度校准的ESRC框架，通过移除公开账号的直接标识符、按社区或时间拆分用户记录构建可核验数据集。开放网络实验中，智能体在338名Hacker News用户中正确识别226名，召回率67%、精确率90%；在选取的33份科学家访谈中，人工判断9人被正确识别，但身份匹配无法完全核实。封闭候选集实验中，LinkedIn到Hacker News匹配在99%精确率下的召回率由传统基线的0.1%提高至45.1%，Reddit电影社区匹配达到2.8%；相隔一年、包含5000个查询和10000个候选的时间拆分评估中，完整流程在90%和99%精确率下分别达到67.3%和38.4%召回率，不过主要实验假定每个查询均有真实匹配，人工匿名化与同账号拆分也可能高估真实匿名用户的可识别性，百万级规模结果属于外推。

**阅读价值：**可为访谈文本、社区记录等数据发布前的再识别风险评估提供参考，尤其用于检验删除姓名和账号后仍残留的语义关联风险；分阶段消融及固定精确率下的召回率有助于比较隐私评估方法。报告提出访问限流、抓取检测、批量导出限制和模型滥用监测作为潜在缓解方向。

**证据与限制：**公开关联账号的用户可能披露更多个人信息，同一账号拆分也不等同于真实跨平台匿名账号；训练数据不透明，无法充分分离记忆与推理贡献。大候选集表现为粗略外推，极低匹配先验下的分析未覆盖最强排序校准流程；缓解措施未获实验证实，匹配代码和处理后数据未公开，限制独立复现。

[原文](https://arxiv.org/pdf/2602.16800)
