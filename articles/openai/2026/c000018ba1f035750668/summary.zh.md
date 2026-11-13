---
article_id: c000018ba1f035750668
source_content_hash: 0c2696d47451cf58c10a16ed2c3ab0d16769becc5738a873597b8b64ad738346
generated_at: '2026-11-13T06:52:42+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: ece56581aedb48
source_anchor: we take recent conversations from deployment, remove the original assistant
  response from the older model
validation: schema, Chinese text, exact source anchor, source version
---

# 通过部署模拟在发布前预测模型行为

文章提出 Deployment Simulation：在去标识化的近期真实对话上下文中，用候选模型重新生成回复，估计发布后的不良行为频率并发现新失效模式。官方在约一百三十万段 GPT‑5 系列 Thinking 对话上分析二十类行为，报告预测的中位乘法误差为 1.5 倍，其中 GPT‑5.4 Thinking 的预测经过预注册。研究还探索以工具模拟扩展到编程代理，并发现模拟对话可降低模型识别评测场景的倾向。

**阅读价值：**为模型发布前风险评估提供可在上线后核验的频率预测方法，也为研究真实上下文覆盖、评测识别和工具环境保真度提供参考。

**证据与限制：**其余部署预测主要为回溯分析；当前实验不能可靠衡量频率低于每二十万条消息一次的行为，且受环境保真度、输入分布变化和思维链可监测性限制，不能替代红队及尾部风险评测。

[原文](https://openai.com/index/deployment-simulation)
