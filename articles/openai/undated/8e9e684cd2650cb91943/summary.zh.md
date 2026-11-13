---
article_id: 8e9e684cd2650cb91943
source_content_hash: ac41f9f051b05998d5ce6d474646ff985c5ac1f3bbe78243f3f4b132d85463b1
generated_at: '2026-11-13T15:10:18+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ac41f9f051b05998d5ce
source_anchor: comparing outcomes for 39,849 patient visits performed by clinicians
  with or without access
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:10:18+00:00'
  source_content_hash: ac41f9f051b05998d5ce6d474646ff985c5ac1f3bbe78243f3f4b132d85463b1
---

# AI Consult：内罗毕初级诊疗中基于 LLM 的临床决策支持真实世界研究报告

报告由 OpenAI 与肯尼亚内罗毕 Penda Health 合作，评估 LLM 临床决策支持工具 AI Consult 在真实诊疗中的效果。该工具作为'安全网'嵌入 EMR，在关键工作流节点后台异步调用 GPT-4o，通过红/黄/绿三级界面提示潜在文档和临床决策错误，红色警报需强制确认，最终决策仍由临床医生做出。研究为聚类分配的质量改进研究，覆盖2025年1月30日至4月18日的39,849次就诊、106名临床医生和15家诊所，由108名独立盲评医生对5,666次就诊的去标识文档评分。主要结果显示：AI 组相对非 AI 组，问诊史错误减少31.8%（NNT 11.3）、检查错误减少10.3%、诊断错误减少16.0%（NNT 18.1）、治疗错误减少12.7%（NNT 13.9）；按 Penda 年40万就诊量推算，每年可减少约22,102例诊断错误和28,880例治疗错误。GPT-4.1 和 o3 评分得到更大效应量（如治疗错误减少21.5%/19.1%）。效果在主动推广期（3月1日后）明显强于熟悉期；AI 组'初始红标'比例从45%降至35%，提示医生内化了反馈。患者随访自报结局无统计学差异（3.8% vs 4.3% 未好转）；12份患者安全报告中无 AI 建议直接致害案例。

**阅读价值：**展示了 LLM 临床决策支持在真实基层医疗中的首个大规模活体部署评估，说明模型能力、贴合临床流程的实现（异步红黄绿界面、阈值调校、本地化提示）和主动推广（同伴辅导、'left in red'指标监测、激励）三者缺一不可；其研究设计、GEE/修正泊松回归方法和实施策略可作为医疗机构部署 AI CDS 的参考模板，LLM 评分与医生评分的一致性结果对规模化质量评估也有参考价值。

**证据与限制：**该研究为质量改进研究而非随机对照试验，在 Penda 这一数字化程度高、流程成熟的单一体系内进行，外部效度有限；医生评分者间一致性仅为一般（Fleiss' κ 约0.22–0.29），LLM 评分可能受 Goodhart 效应影响；患者自报结局缺失率约60%，分析仅为探索性且研究未针对该结局设定检验效能；临床医生问卷回复率63%/47%；研究中 GPT-4o 为当时所用模型，报告基于2025年初的部署数据，结果不代表其他环境和后续版本的表现。

[原文](https://cdn.openai.com/pdf/a794887b-5a77-4207-bb62-e52c900463f1/penda_paper.pdf)
