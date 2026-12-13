---
article_id: 2349adbe13dcaf9dab14
source_content_hash: c838fc423cf2f0119ecb01431ff1ef6e708ef4383c3557093f3d28bd125170e0
generated_at: '2026-12-13T12:38:12+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: c838fc423cf2f0119ecb
source_anchor: we see a 47.2% improvement in one of our priority mitigations
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:38:12+00:00'
  source_content_hash: c838fc423cf2f0119ecb01431ff1ef6e708ef4383c3557093f3d28bd125170e0
  reading_scope: full_text
---

# Anthropic 介绍选举相关风险的测试与缓解流程

博客介绍了Anthropic在2024年多国选举前测试模型选举风险的流程：先由外部专家进行Policy Vulnerability Testing（PVT）深度定性测试，再用自动生成的大规模评估扩展覆盖面，随后实施系统提示更新、模型微调、使用政策修订、平台审计与查询重定向等缓解措施，并用相同测试协议复测效果。两个案例显示系统提示中加入知识截止日期带来一项优先缓解指标47.2%的改进，微调使模型在合适场景下引用权威来源的频率提升10.4%。

**阅读价值：**展示了AI安全团队可复用的"专家测试—自动评估—缓解—复测"迭代框架，包括如何用few-shot提示扩展测试问题集、如何抽样人工验证自动评估质量（700余道EU选举题中抽样64题，89%相关），以及发布在Hugging Face的选举问题评估数据集可直接用于类似测试。

**证据与限制：**改进百分比来自Anthropic自建的自动评估和自报数据，题集中含模型生成问题（约11%抽样不相关），部分结果有噪声；测试以EU选举管理为主题，不代表所有地区或所有风险场景；博客介绍的是当时的措施，未声称完全消除风险。

[原文](https://www.anthropic.com/news/testing-and-mitigating-elections-related-risks)
