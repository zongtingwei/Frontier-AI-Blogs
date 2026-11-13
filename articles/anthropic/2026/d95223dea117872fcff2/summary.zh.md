---
article_id: d95223dea117872fcff2
source_content_hash: b651568a12bea11d9b0128e1dedf17d600d269f8f1facb0fe574bbf452788509
generated_at: '2026-11-13T06:37:45+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 40f71b6075c818
source_anchor: None of the three tools beats the transcript-only baseline (Figure
  4).
validation: schema, Chinese text, exact source anchor, source version
---

# 这会改变你的回答吗？用反事实实验评估真实场景中的大语言模型行为解释

研究提出 CHIVE 代理流程，从模型对话中发现异常行为，通过修改提示并重复采样测量行为变化，生成反事实评估和训练数据。实验中，配备激活预言机、自然语言自编码器或稀疏自编码器的预测代理，均未优于只读对话记录的基线。研究还用这些数据训练 Qwen3-8B 与 Qwen3.5-397B-A17B 预测提示修改的影响，在未参与训练的提示线索任务及其他留出场景中观察到改善。

**阅读价值：**为检验模型行为解释提供可操作的参考：用干预后的实测结果评估解释，并设置只读对话基线，区分工具新增证据与记录中已有信息。

**证据与限制：**开放式解释由模型生成，不被视为真值；评估多涉及较简单行为，与系统卡中的复杂内部状态调查存在差异。无增益结果仅约束所测工具和设置，不能证明所有可解释性方法无效，工具读出对因果主张仍只提供提示性证据。

[原文](https://alignment.anthropic.com/2026/chive)
