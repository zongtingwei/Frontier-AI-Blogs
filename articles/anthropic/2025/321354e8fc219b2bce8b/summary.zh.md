---
article_id: 321354e8fc219b2bce8b
source_content_hash: 9e83c21b966ff20455184f2d346de205110fac6df3aff5ca3b944f440ab2e476
generated_at: '2026-11-13T15:01:50+00:00'
language: zh-CN
method: api_reading
generator: k3.1-pro-highspeed
batch_id: 9e83c21b966ff2045518
source_anchor: We evaluated our agent across 100 Python packages covering 933 modules
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T15:01:50+00:00'
  source_content_hash: 9e83c21b966ff20455184f2d346de205110fac6df3aff5ca3b944f440ab2e476
---

# 基于智能体的属性测试：在 Python 生态中发现缺陷

报告提出基于大语言模型智能体的属性测试（PBT）流程：在 Claude Code 上通过提示词驱动 Claude Opus 4.1，读取代码与文档，提出函数内及跨函数性质，用 Hypothesis 生成并执行测试，复核失败后输出含复现脚本和可选补丁的报告；报告未训练新模型。评测覆盖100个 Python 包的933个模块，样本包括标准库、精选第三方包及下载量前5000包中的随机样本，共生成984份报告，涉及786个模块，总运行136.6小时、API成本5474.20美元。人工复核的抽样报告中，56.0%为有效缺陷，32.0%有效且值得上报；最终评分最高的21份中，18份有效、17份值得上报。研究者人工上报5项问题，其中4项附补丁、3项补丁成功合并，包括 NumPy Wald 分布产生负采样等问题。报告还按56%的比例外推每个有效缺陷成本为9.93美元，并将该值界定为实际应用成本的上限估算。

**阅读价值：**可用于为 Python 模块自动构造不变量、往返及跨函数测试，并生成最小复现和候选补丁；抽样有效率、模块成本与提示词流程也为维护者安排人工复核和估算审计预算提供参考。

**证据与限制：**984份报告未全部人工复核；56%和32%来自初评得分前80%报告中随机抽取的50份，初始评审者一致性仅κ=0.31，误报发现率的95%置信区间为30.2%至57.8%。智能体可能把有意设计误判为缺陷，python-dateutil 案例即体现语义歧义。结果仅覆盖 Python、Hypothesis 和 Claude Opus 4.1 设置；9.93美元是比例外推，而非逐缺陷实测成本。

[原文](https://arxiv.org/pdf/2510.09907)
