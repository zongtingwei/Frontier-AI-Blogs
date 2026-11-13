---
article_id: 10b59b402b80208a6b65
source_content_hash: ee87bb2a00e509a6d0ada95353fdc1413e75c42f5d8e262f69e184ddf0245373
generated_at: '2026-11-13T07:36:38+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: ce0501fb0e72f7
source_anchor: each sample is labeled 3 times by separate annotators.
validation: schema, Chinese text, exact source anchor, source version
---

# 推出 SWE-bench Verified：经人工核验的软件修复评测集

文章介绍 SWE-bench Verified，从原评测中筛选500个经人工核验的任务，排除描述不足、测试不公平等问题，并配合 Docker 评测环境提高可复现性。93名开发者参与审核1,699个随机样本，每个样本由三人标注并按最严重意见筛选；官方报告 GPT‑4o 配合最佳受测开源代理框架得分33.2%，高于原测试集的16%，同时强调需解释数据筛选对分数的影响。

**阅读价值：**为编码代理评测提供样本审查、测试有效性核验和按难度分层分析的方法，也提醒能力评估应同时考察模型与代理框架。

**证据与限制：**保守筛选可能误删有效任务并改变难度分布；数据来自公开 Python 仓库，存在训练污染风险，静态测试通过率不能完整代表实际工程能力或模型自主性风险。

[原文](https://openai.com/index/introducing-swe-bench-verified)
