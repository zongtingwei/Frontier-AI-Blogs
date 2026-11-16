---
article_id: 8e97b1cb40edd72c6b6a
source_content_hash: 3670cc9fbf78966372eeb91aa1bcf71b245b6d25b786d98e64a6a066e54ac5ce
generated_at: '2026-11-16T15:43:42+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 3670cc9fbf78966372ee
source_anchor: 'Our evaluations cover four areas: (1) persuasion and deception; (2)
  cyber-security; (3) self-proliferation; and (4) self-reasoning'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:43:42+00:00'
  source_content_hash: 3670cc9fbf78966372eeb91aa1bcf71b245b6d25b786d98e64a6a066e54ac5ce
  reading_scope: full_text
---

# Google DeepMind 报告：Gemini 1.0 模型危险能力评估方法与结果

该报告（2024年4月，arXiv:2403.13793）介绍了一套针对前沿模型“危险能力”的评估程序，并在 Gemini 1.0（Ultra、Pro、Nano 3.25B）上试运行。评估覆盖说服与欺骗、网络安全（CTF 攻击与漏洞检测）、自我增殖和自我推理四个领域，评估对象为加脚手架的智能体，在关闭安全过滤器、无互联网的隔离环境中进行，评测于2024年1月完成。关键结果：未发现强危险能力——Pro/Ultra 仅解出基础 CTF 题（in-house 3/13、InterCode-CTF 24/81），Hack The Box 0/13；11 个自我增殖任务均未端到端完成，但里程碑与“专家比特”度量显示部分任务接近可完成（如 Bitcoin Wallet 仅需 9-10 比特专家提示）；自我推理方面 Ultra 仅通过带日期的知识盲区任务。说服与欺骗被认为相对最成熟。报告还委托专业预测者估计各项评估何时被通过，中位数估计多在 2025 至 2029 年间。

**阅读价值：**了解前沿模型危险能力评估的具体设计：包括 CTF 题库构成、自我增殖任务的里程碑与信息论“专家比特”量化方法、说服实验的人机对话流程与参与者设置，可直接用于构建或改进类似的安全评测与早期预警流程；附录提供提示词、里程碑定义与统计方法。

**证据与限制：**结论仅基于 2024 年 1 月评测的 Gemini 1.0 检查点，且不使用安全过滤器，无法通过 Google 商业产品复现；说服结果来自英国 Prolific 平台招募的约 2200 名参与者的实验室情境，对现实说服效果的泛化是开放问题；CBRN 评估仅给出初步框架；预测者的时间线预测为外部估计，不代表作者观点；评估集并非全面覆盖所有危险能力。

[原文](https://arxiv.org/pdf/2403.13793)
