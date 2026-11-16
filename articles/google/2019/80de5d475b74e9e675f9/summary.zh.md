---
article_id: 80de5d475b74e9e675f9
source_content_hash: 07a36b99d065518f4a0e2ab0cc98275afe1c62ceb7d1cc94ad00736019ebe7ef
generated_at: '2026-11-16T11:11:52+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 07a36b99d065518f4a0e
source_anchor: the AI could accurately predict AKI in patients up to 48 hours
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:11:52+00:00'
  source_content_hash: 07a36b99d065518f4a0e2ab0cc98275afe1c62ceb7d1cc94ad00736019ebe7ef
  reading_scope: full_text
---

# AI 提前预测急性肾损伤与 Streams 服务评估

博客介绍与美国退伍军人事务部合作的 Nature 研究：模型使用一百多个 VA 站点的去标识化电子病历，最早可比当时诊断提前 48 小时预测急性肾损伤（AKI），并正确预测了 10 名后来严重恶化至需要透析患者中的 9 名。同期发表的 Streams 服务评估显示，该当时不含 AI、使用既有全国 AKI 算法的应用使紧急病例在 15 分钟内获专科审阅，漏诊率由 12.4% 降至 3.3%，AKI 患者平均入院成本降低 17%。

**阅读价值：**可区分早期风险预测模型与临床信息传递工具的作用，并为研究可解释预警、专科响应流程及数字医疗评估提供具体指标。

**证据与限制：**预测结果来自 VA 数据集研究，不等于前瞻部署已改善患者结局，扩展至脓毒症仅为未来设想；Streams 的评估来自 Royal Free 的早期服务实践，其收益不能归因于 AI，模型当时也尚未整合进 Streams。

[原文](https://deepmind.google/blog/using-ai-to-give-doctors-a-48-hour-head-start-on-life-threatening-illness)
