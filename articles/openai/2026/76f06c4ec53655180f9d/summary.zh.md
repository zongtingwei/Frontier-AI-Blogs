---
article_id: 76f06c4ec53655180f9d
source_content_hash: 64275f151bd48b2941114c76c13a24d52e7b478b32c102143335e93d1b18c115
generated_at: '2026-11-13T15:01:32+00:00'
language: zh-CN
method: api_reading
generator: k3.1-pro-highspeed
batch_id: 64275f151bd48b294111
source_anchor: GeneBench addresses this gap with 103 evaluations targeting quantities
  of direct practical relevance
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T15:01:32+00:00'
  source_content_hash: 64275f151bd48b2941114c76c13a24d52e7b478b32c102143335e93d1b18c115
---

# GeneBench：基因组学多阶段推断智能体基准报告

报告提出 GeneBench，用覆盖10个领域的103项任务评估 AI 智能体从存在误差的组学数据到定量结论的完整分析能力；任务以构建式模拟数据呈现，要求处理质控、测量误差、选择偏倚、混杂和模型选择，每题含3—13个相互依赖的推断决策点（中位数6）。智能体仅获最小提示、分阶段文件和通用 Python 科学库，在无联网、无专用生信工具的沙箱中运行；评分依据可恢复目标及校准容差进行二元判定，并以消融检查合理但错误的路径是否产生明显不同答案。每个模型—题配置有14—60次有效运行，平均28.7次：GPT-5.5在xhigh设置下平均通过率为25.0%，独立Pro测试框架中的GPT-5.5 Pro为33.2%，最强外部基线Gemini 3.1 Pro为11.2%；GPT-5.5 Pro和GPT-5.4 Pro仍分别有60.2%和62.1%的题目重复运行通过率低于20%。轨迹人工检查显示，通过率随决策链增长而下降，常见失败是模型注意到局部诊断信号，却未将其转化为后续修正或模型选择，报告因此将该能力判定为尚不可靠。

**阅读价值：**可用于比较智能体端到端科学数据分析、长链推断和诊断后纠错能力，并通过分领域任务及失败轨迹定位质控遗漏、选择偏倚处理不足等具体弱点；LDL-C GWAS案例还提供了表型校准、逆概率加权和变异质控的可复核设计与消融示例。

**证据与限制：**结果属于模拟基准上的模型评测，不代表真实科研、湿实验或临床验证；模拟题未复现真实分析的文档缺口、数据规模及研究特异性异常。二元评分无法区分完成部分决策链与首步即失败，Pro与主线结果因测试框架不同而分列，各模型重复次数不同也影响区间精度；报告未因服务条款限制评测Anthropic模型，成本与人工耗时比较仅为说明性估算。

[原文](https://cdn.openai.com/pdf/6dc7175d-d9e7-4b8d-96b8-48fe5798cd5b/oai_genebench_benchmark.pdf)
