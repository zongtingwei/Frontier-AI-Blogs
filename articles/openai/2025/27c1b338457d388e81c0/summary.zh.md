---
article_id: 27c1b338457d388e81c0
source_content_hash: b1ab109cf5ea68dbfaced2a03dc00b7a93975f245dee5cf7758f48197816a28f
generated_at: '2026-11-13T15:34:10+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: b1ab109cf5ea68dbface
source_anchor: All three agents failed to effectively factor in compute and time limitations
  to their strategies.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:34:10+00:00'
  source_content_hash: b1ab109cf5ea68dbfaced2a03dc00b7a93975f245dee5cf7758f48197816a28f
---

# MLE-bench：机器学习智能体端到端工程能力评测报告

报告将75项Kaggle竞赛改造成离线机器学习工程基准，提供任务说明、数据和本地评分代码，多数任务重新划分训练与测试集，以历史私有排行榜的奖牌门槛衡量表现，要求智能体自行准备数据、训练模型、调试并提交预测，主实验每次提供24小时和一张A10 GPU，同时比较不同语言模型与智能体框架。主结果中，o1-preview搭配采用解法树搜索的AIDE，平均获牌率为16.9%，同框架GPT-4o为8.7%，而GPT-4o搭配MLAB和OpenHands分别为0.8%和4.4%；允许八次尝试时，o1-preview至少一次获牌的竞赛比例升至34.1%，GPT-4o延长至100小时后获牌率升至11.8%，但增加GPU未显示明确收益。轨迹分析发现智能体常无法生成有效提交、提前结束或忽视资源限制；报告结合代码查重、日志审查、竞赛熟悉度分析和描述改写，未发现已检查获牌提交的抄袭或违规，也未发现GPT-4o成绩受记忆系统性抬高的证据，但不能排除更隐蔽的污染，结果亦不代表完整科研能力或同条件下超越人类。

**阅读价值：**可用于比较模型与智能体框架在数据处理、训练、调试和实验迭代中的综合表现，并为重复尝试、运行时长及硬件预算的配置提供实测参考；公开基准代码、评分方法和失败轨迹也便于复现评估与改进提交验证、资源管理和解法选择。

**证据与限制：**任务已有明确目标、较整洁的数据和固定指标，未覆盖科研问题定义及数据、指标设计；重划数据、重写评分代码和技术年代差异限制了与历史参赛者的直接比较。污染实验主要针对GPT-4o，代码查重难以识别高层策略复用；多次尝试指标不等于单次成功率。完整运行一个种子的主实验预算为1800 GPU小时，另有较高模型调用成本。

[原文](https://arxiv.org/pdf/2410.07095)
