# Anthropic 负责任扩展政策（RSP）实施经验总结

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-05-20

博客介绍 Anthropic 发布的首版负责任扩展政策（Responsible Scaling Policy）在实施中的反思，目标是防范前沿模型的灾难性安全失效与滥用。文中列出五项高层承诺：确立并发布“红线能力”、开展前沿风险评估、建立 ASL-3 安全标准并在必要时暂停训练或部署、迭代扩展政策、设置保障机制。还总结了威胁建模、评估方法（问答数据集、人类试验、自动化任务评测、专家红队）的优劣，以及防模型权重窃取的安全措施与内部监督结构，并宣布正在制定更新版 RSP。

### 用途

可用于了解前沿 AI 实验室如何将高风险安全管理框架落地：包括红线能力与 ASL 等级的设计逻辑、各类能力评估方法的适用场景与局限、防内部窃取的多方授权与限时访问控制实践，以及独立审计和员工匿名举报等保障机制，对设计 AI 安全治理流程具有参考价值。

### 证据与限制

内容为 Anthropic 对自身政策的阶段性自述，实施效果未经外部独立验证；专家对 CBRN 等风险优先级存在合理分歧，威胁模型仍不完善；能力诱导（elicitation）无法保证穷尽所有危险能力；博客发布于 AI 首尔峰会前，所述 ASL-3 标准当时仍在建设中，具体控制细节与最终效果未在本文给出。

[原文](https://www.anthropic.com/news/reflections-on-our-responsible-scaling-policy)
