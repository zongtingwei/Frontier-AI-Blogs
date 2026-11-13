---
article_id: 25ee161a9d20c8278065
source_content_hash: 391ebcf3ca0fb133853e0d7f9d8b0b98b80c335c0114957d81bdff023558f89c
generated_at: '2026-11-13T15:38:53+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 391ebcf3ca0fb133853e
source_anchor: Both of these summaries concur with manual analysis of the data, and
  demonstrate
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:38:53+00:00'
  source_content_hash: 391ebcf3ca0fb133853e0d7f9d8b0b98b80c335c0114957d81bdff023558f89c
---

# 大语言模型辅助 Polis 大规模公共讨论的机会与风险

报告以2018年美国肯塔基州 Bowling Green 约2000人参与的 Polis 公开讨论数据为主，探索当时的 Claude 如何结合评论及投票统计，辅助主题分类、群体观点摘要、共识陈述生成与投票预测；Polis 原有流程通过投票矩阵的主成分分析和 K-means 聚类识别意见群体，实验在此基础上增加语言分析。约8K上下文实验采用分批处理与合并，得到与人工分析基本一致的两级主题及摘要，但部分表述未明确群体支持哪一方；100K上下文实验一次纳入全部评论及分组投票数据，报告认为其摘要更细致、更能解释立场，而投票预测使用未经微调或 RLHF 的1700亿参数模型、最多最近30次投票，预测概率呈近乎完美的统计校准，多数案例置信度至少90%，这不等于整体准确率达到90%。另让 Claude 自行投票的偏差测试发现，其回答更接近社会立场较进步的群体；报告因此强调参与者反馈、人工审核和区分实测与推断票数，生成共识是否获真人支持尚未验证，也反对以模拟参与者替代真实公众。

**阅读价值：**为公共咨询平台设计评论分类、分组摘要和遗漏检查提供方法参考，并展示如何利用真实投票分布检验模型偏向；上下文长度对摘要细节的影响，可用于规划分批汇总与整段分析的比较实验。

**证据与限制：**证据主要来自单次地方讨论的试点，主题与摘要评价以定性比较为主，未严格检验主题稳定性，也未量化实际节省的人工时间或真实讨论成效。实验调用可返回概率的内部 API，代码共享与复现受限；投票校准结果不能直接推广到其他人群，生成共识及多项主持、审核和评论分发方案仍待现场验证。

[原文](https://arxiv.org/pdf/2306.11932)
