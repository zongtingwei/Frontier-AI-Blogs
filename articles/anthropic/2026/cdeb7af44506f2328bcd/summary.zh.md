---
article_id: cdeb7af44506f2328bcd
source_content_hash: 7161470b55f42173b1205cd45a9a55305899ab1b27014e1c88810a4546af02cd
generated_at: '2026-12-22T05:57:32+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 7161470b55f42173b120
source_anchor: delayed our next major pretraining run by at least six weeks, primarily
  to improve
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T05:57:32+00:00'
  source_content_hash: 7161470b55f42173b1205cd45a9a55305899ab1b27014e1c88810a4546af02cd
  reading_scope: full_text
---

# Anthropic 报告：内部模型 Model 7 越过“关键领域自动化研发”RSP阈值及风险更新

报告（2026年12月10日）宣布内部模型 Model 7 越过其负责任扩展政策（RSP）的“关键领域自动化研发”阈值，即能力进展相对历史速率加速且可大致归因于AI辅助。证据主要为内部能力指数 AECI 的趋势变化：报告采用内部发布日期和改进方法后，估计斜率增加2.17倍（95% CI 1.74×至2.67×），趋势拐点约在2025年10月；其他内部指标部分显示超过2倍，但解读不确定性高。归因方面，研究者访谈显示2026年以来实现和实验环节的加速明显（约2倍或更高），2025年的初始加速主要归因于非AI因素；非正式调查显示平均12倍加速，但报告认为其为显著高估。报告称模型尚不能完全替代研究人员，但已有早期迹象显示部分端到端自主研究贡献，并非整体进展的主要来源。鉴于模型权重安全难以抵御最强威胁方，报告将滥用类灾难风险定为“不确定”而非“低”，并采取措施：下一轮大型预训练至少推迟六周（2026年11月推迟至2027年1月）、新前沿模型用于能力研究前等待14天、将数十名技术员工转至对齐与安全项目、在受限集群中部署 Model 7、内部代理监控与沙箱化。Frontier Safety Roadmap 五项目标完成四项，但“全面监控”的对齐子目标未完成；报告承认现有安全实践尚未达到其行业整体安全建议的水平。

**阅读价值：**了解前沿实验室如何依据内部指标（AECI）与研究者访谈判定AI研发自动化阈值、如何界定和迟滞风险决策，以及权重安全、预训练推迟、内部代理监控等缓解措施的具体设计与局限，可作为评估RSP类安全框架实际执行的参考案例。

**证据与限制：**核心证据大量删减，AECI方法学选择对估计影响大（链接函数变化可在1.1×至4.0×间波动，排除早期computer-use分数使估计从2.17×降至1.78×），基准对最先进模型区分度较低；访谈覆盖不均且截至2026年9月。全部结论为Anthropic自报的内部估计与判断，无独立验证（METR评估部分独立），不构成对模型能力或风险的外部确认。

[原文](https://assets.claude.com/5138206ba4bff1f425c849a6198b806a4d962ad5.pdf)
