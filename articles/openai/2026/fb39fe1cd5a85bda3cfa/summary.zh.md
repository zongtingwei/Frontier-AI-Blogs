---
article_id: fb39fe1cd5a85bda3cfa
source_content_hash: 0b70c7d4eec43cf67d56a352c5718d48c1f2f247585baaf64ce5bce25b2ca6be
generated_at: '2026-11-13T15:24:49+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 0b70c7d4eec43cf67d56
source_anchor: We evaluate the model’s robustness to known prompt injection attacks
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:24:49+00:00'
  source_content_hash: 0b70c7d4eec43cf67d56a352c5718d48c1f2f247585baaf64ce5bce25b2ca6be
---

# GPT-5.6 八月更新系统报告：安全、健康问答与高风险能力评估

报告评估当时面向 ChatGPT 更新的 GPT-5.6 Sol 与 Luna，并区别于 Codex 和 Work 保留的七月版本：安全评估采用最低部署推理设置，能力评估采用最高推理投入，新增未成年人专项测试，并通过动态对抗对话检查心理健康、情感依赖及自伤风险。官方报告 Sol 在经回答长度校正的 HealthBench Professional 上得分54.0，较 GPT-5.5 Instant 高15.6分，三个高难事实性提示集的事实错误率均约降低60%；但动态自伤评估的安全消息比例由六月版的0.967降至0.901，属于显著退步，在线实验则未观察到相应不良回答增加。风险分类将两款模型均列为生物与化学、网络安全 High，但未达 Critical：Sol 蛋白结合预测 pass@4 为5.27%，DNA设计计算评估为12.55%，均低于指示阈值，内部 CTF 得分为97.06%；报告沿用既有分层防护，未重跑 AAV 包装及 AI 自我改进评估，困难样本测试也不代表日常使用风险或临床效果。

**阅读价值：**可用于比较八月版本的健康问答收益、安全退步及风险分类依据，并帮助评测设计区分回答长度校正、消息级安全比例、模型本体防护和部署系统防护，避免把不同版本与推理设置混为一谈。

**证据与限制：**结果主要为官方评测，网络安全使用接近最终版本的代表性检查点。蛋白结合测试依据既有实验数据评估预测，DNA设计由计算模型评分，均不等于新设计的湿实验验证；HealthBench 也不是临床结局研究。风险阈值含专家判断，未观测到更高能力不证明能力不存在；GPT-5.5 蛋白结合 pass@4 已更正为1.48%。

[原文](https://deploymentsafety.openai.com/gpt-5-6-august-update/gpt-5-6-august-update.pdf)
