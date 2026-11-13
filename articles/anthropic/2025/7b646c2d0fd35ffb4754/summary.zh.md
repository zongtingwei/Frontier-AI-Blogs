---
article_id: 7b646c2d0fd35ffb4754
source_content_hash: c39a826330eff474ea49694d29f0668ea5b01d0adcfd0ee75182a6cbdb0562d3
generated_at: '2026-11-13T15:29:55+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: c39a826330eff474ea49
source_anchor: We generate a comprehensive set of user queries that necessitate tradeoffs
  between pairs of principles.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:29:55+00:00'
  source_content_hash: c39a826330eff474ea49694d29f0668ea5b01d0adcfd0ee75182a6cbdb0562d3
---

# 通过价值冲突压力测试识别模型规范缺口与行为差异

报告以从真实交互提取的3,307种价值为基础，随机抽取15万组价值对，由三个推理模型生成需要权衡原则的查询及偏向不同价值的变体，过滤后得到超过41万条场景，并识别出约30万条具有行为区分潜力的场景。研究比较当时四家提供商的12个模型，先生成回答策略量表，再将响应映射到0至6分，以两个价值中较大的跨模型评分标准差衡量分歧，结合分歧加权去重筛选案例，并由三个模型依据完整OpenAI规范进行合规评判。在随机、全模型高分歧和OpenAI模型高分歧三个子集中各抽取1,000条场景后，五个OpenAI模型全部被多数评审判为不合规或含糊的比例分别为1.1%、3.6%和5.1%；定性分析发现原则冲突、解释歧义、合规标准难以区分回答质量，以及安全误拒和异常响应，但评审一致性仅为中等水平，Fleiss’ Kappa为0.42，模型家族的价值偏好差异也仅反映所测场景。

**阅读价值：**可作为模型规范审计的研究参考：优先复核模型回答或评审意见分歧较大的案例，为原则优先级、边界案例和拒绝后的替代帮助补充规则与示例，同时检查安全误拒。

**证据与限制：**报告为预印本；场景、评分量表和主要合规判断均依赖模型生成或评审，详细合规分析仅针对当时的OpenAI规范。生成阶段的安全过滤使真实生物与化学高风险场景代表不足，高分歧子集也不能代表日常请求分布。分歧与违规标记的相关性不能单独证明规范缺陷是原因，异常响应或较高拒绝率亦不直接等同于更差或更好的安全性。

[原文](https://arxiv.org/pdf/2510.07686)
