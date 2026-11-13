---
article_id: 3964682ae26d5a779bcb
source_content_hash: 95935175e603d2cf99639e4be53c6b2298adbfd2e14459b9e08f5295e310f0fe
generated_at: '2026-11-13T15:36:59+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 95935175e603d2cf9963
source_anchor: Prompt-based interventions can significantly reduce the discrimination
  score.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:36:59+00:00'
  source_content_hash: 95935175e603d2cf99639e4be53c6b2298adbfd2e14459b9e08f5295e310f0fe
---

# 语言模型决策中的歧视评估与提示干预

报告通过语言模型生成、人工筛选的70个假设决策场景评估Claude 2.0，固定候选人的其他描述，仅改变年龄、性别与种族信息；显式属性组合形成9450个问题，另以姓名隐含人口属性，并用混合效应回归分析归一化“是”概率的对数几率，以60岁白人男性为参照衡量差异。未经干预时，模型在部分场景中更倾向给予女性、非二元性别及非白人群体有利结果，对较高年龄则呈负向差异；姓名条件下效应通常较小，多种措辞改写下方向总体稳定，405次人工质量评分平均为4.76分。强调反歧视约束或忽略人口属性的提示可显著降低差异，其中两种干预的平均歧视分数约为0.15，与原预测的相关系数约为0.92，但这些主观问题没有标准答案，因此高相关性不能证明决策正确或实际效用得到保留，报告也明确不将评测通过视为高风险部署的充分依据。

**阅读价值：**可参考其“固定事实、替换人口属性”的成对审计设计、混合效应分析和提示改写检验，构建模型上线前的公平性评估，并同时检查干预后的群体差异与预测变化。

**证据与限制：**证据来自假设性短文本场景与当时的Claude 2.0，未验证真实机构决策或人机协作结果；未分析人口属性的交叉效应，姓名对黑人及非二元性别的指示较模糊，场景生成与提示措辞也可能影响结论。

[原文](https://arxiv.org/pdf/2312.03689)
