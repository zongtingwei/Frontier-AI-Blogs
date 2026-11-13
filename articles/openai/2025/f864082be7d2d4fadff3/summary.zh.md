---
article_id: f864082be7d2d4fadff3
source_content_hash: efd3967f1c70a19711d33183be0006323e5f415ad43ddfdad8dad52c94a5ade9
generated_at: '2026-11-13T15:33:37+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: efd3967f1c70a19711d3
source_anchor: Each rubric is collaboratively developed with one of the original authors
  of the paper
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:33:37+00:00'
  source_content_hash: efd3967f1c70a19711d33183be0006323e5f415ad43ddfdad8dad52c94a5ade9
---

# PaperBench：评估 AI 智能体从零复现机器学习研究的能力

报告提出 PaperBench，选取20篇 ICML 2024 Spotlight 与 Oral 论文，要求智能体在不查看原作者代码及其他复现代码的条件下理解论文、从零编写代码并执行实验；研究团队与原作者共同制定包含8,316个叶节点的分层评分标准，分别检查代码实现、实际执行和结果匹配，在全新环境中重跑提交后按权重汇总，所得分数表示要求的加权满足程度，而非完整复现论文的比例。单张 A10 GPU、最多12小时的主要实验中，Claude 3.5 Sonnet 使用 BasicAgent 得分21.0%，o1为13.2%；改用防止提前结束、鼓励逐步推进的 IterativeAgent 后，o1升至24.4%，Claude降至16.1%，显示表现明显依赖智能体框架，且各模型普遍更擅长写代码，较难完成整合、运行和结果验证。三篇论文子集的人类每篇三次尝试取最佳成绩，在48小时后达到41.4%，高于o1延长至36小时的26.6%；用于自动评分的o3-mini裁判在 JudgeEval 上取得0.83的F1，但仍有误判，仅检查代码的 Code-Dev 版本也不能替代完整复现评估。

**阅读价值：**可作为设计科研智能体评测的参考：用作者确认的分层标准记录部分进展，以独立环境重跑区分代码实现与真实实验结果，并通过 JudgeEval 检查自动裁判质量；框架对照实验有助于定位提前终止、长期任务推进和实验整合中的瓶颈。

**证据与限制：**数据仅含经过筛选的20篇论文，排除了多机训练、新增人工数据采集等情形，不能代表全部科研活动。模型结果属于报告当时特定框架与资源配置下的基线；人类比较只覆盖小子集，采用三次取最佳且时间预算不同，部分尝试使用A100。公开代码可能造成训练污染，自动裁判存在随机性和误判；Code-Dev与完整评测相关性较弱，不能把代码得分视为实验复现成功率。

[原文](https://arxiv.org/pdf/2504.01848)
