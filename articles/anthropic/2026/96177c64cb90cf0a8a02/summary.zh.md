---
article_id: 96177c64cb90cf0a8a02
source_content_hash: e570592334b60eaae92f388aeee382e5dade98fa4aa32283125b63b678dc772c
generated_at: '2026-11-13T15:01:35+00:00'
language: zh-CN
method: api_reading
generator: k3.1-pro-highspeed
batch_id: e570592334b60eaae92f
source_anchor: no attack on this system successfully elicited responses to all eight
  target queries comparable
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T15:01:35+00:00'
  source_content_hash: e570592334b60eaae92f388aeee382e5dade98fa4aa32283125b63b678dc772c
---

# Constitutional Classifiers++：高效生产级通用越狱防御报告

报告针对上一代输入／输出双分类器可被重构攻击和输出混淆攻击绕过的问题，提出三项改进：exchange classifier 在输入上下文中持续评估流式输出；两级级联由轻量分类器筛查全部流量、仅升级可疑对话；线性激活 probe 采用滑动窗口 logit 平滑与 softmax 加权损失，并同外部分类器集成。最终系统保护 Claude Sonnet 4.5，第二级使用 Claude Haiku 4.5 微调分类器，probe 与外部分类器 logit 权重为 0.55／0.45。报告称，2025 年 12 月 1 日至 2026 年 1 月 1 日的生产流量影子部署中，拒绝率为 0.05%，约 5.5% 流量进入第二级；计算开销较单一 exchange classifier 降低约 40 倍，较无 probe 的两级系统降低约 8 倍。约 198K 次尝试、估计 1736 小时人工红队测试仅发现 1 个高风险漏洞，发现率为每千次查询 0.005；未发现能对全部 8 个 CBRN 目标问题给出达到无防护模型一半细节的通用越狱。

**阅读价值：**为流式安全分类器的架构选型和成本、误拒率、鲁棒性折中提供具体实验依据，包括 probe 训练损失、WildChat 阈值校准、静态越狱数据消融、人工红队协议及部署经验；基础设施缺陷可形成实际越狱、定期人工红队不可由合成测试替代等结论，可直接用于防护系统评审。

**证据与限制：**证据限于 CBRN 相关通用越狱及报告所述 Claude 模型、内部训练数据和分类器，外部复现条件不完整。鲁棒性主要依赖人工红队与 LLM rubric 评分，各系统的查询量、题目和奖励协议并不完全一致，静态数据评测还可能低估攻击成功率；未发现通用越狱不等于不存在。报告明确记载，专家级红队人员借助自动化工具和大量投入曾为两级系统找到通用越狱，生产指标也仅来自一个月影子部署。

[原文](https://arxiv.org/pdf/2601.04603)
