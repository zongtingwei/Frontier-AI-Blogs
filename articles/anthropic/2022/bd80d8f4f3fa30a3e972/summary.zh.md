---
article_id: bd80d8f4f3fa30a3e972
source_content_hash: e9bdad398f9f3324d9e0647f900603396b193928bc5b6ba5dacb9200dbe6d7d2
generated_at: '2026-11-13T15:42:38+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: e9bdad398f9f3324d9e0
source_anchor: results are encouraging, with model-assisted humans outperforming machines
  by about 10 percentage points
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:42:38+00:00'
  source_content_hash: e9bdad398f9f3324d9e0647f900603396b193928bc5b6ba5dacb9200dbe6d7d2
---

# 大语言模型可扩展监督的实验框架与人机协作评估

报告提出“夹心式”可扩展监督框架：选择模型能力介于普通参与者与专家之间的任务，让非专家借助模型完成监督，再由专家评价；概念验证采用经RLHF微调的520亿参数对话助手，在MMLU专业知识问答和限时五分钟的QuALITY长文阅读中，仅允许对话交互，并以现有答案标签代替专家评估。每项任务最终纳入四名参与者，人工条件各评估100道验证集题目；模型辅助后的个人平均准确率分别为75.4%和76.8%，高于无辅助时的57.2%和48.6%，也超过最佳自动基线的65.6%和66.9%，按置信度加权汇总后达到78%和86%。参与者通过核查原文、拆分问题及比较模型回答获得帮助，但准确率提高未保证置信度校准改善，MMLU人机团队仍会高度自信地出错；实验还揭示每题答案并排除了两名无辅助表现突出的参与者，因此这些结果支持研究框架的可行性，不能证明对话监督足以可靠约束更强的未来系统。

**阅读价值：**为可扩展监督研究提供可执行的评估框架，可用于比较人工、模型及人机团队的准确率和置信度校准，并为后续研究辩论、自我批评等监督方法提供基线参考。

**证据与限制：**实验仅覆盖两类选择题和小规模参与者，人工与自动基线的评估样本范围不同；标签反馈、参与者筛选及固定模型设置限制外推。专家水平来自既有结果或估计，并非本实验直接测量，也未验证后续微调或高风险实际部署。

[原文](https://arxiv.org/pdf/2211.03540)
