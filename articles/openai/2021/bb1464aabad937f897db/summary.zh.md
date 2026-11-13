---
article_id: bb1464aabad937f897db
source_content_hash: 1881ca20526e3d8cf124b66c30f7c2187b6b32ec3fdd9180acb58efc252cfb2e
generated_at: '2026-11-13T07:47:41+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 2d24642e800dc8
source_anchor: Our prototype copies how humans research answers to questions online
validation: schema, Chinese text, exact source anchor, source version
---

# WebGPT：通过网页浏览提高语言模型的事实准确性

文章介绍 WebGPT 原型，通过微调 GPT‑3 使用文本浏览器搜索、访问网页并收集引文，再结合人工示范和偏好奖励优化回答。官方报告，在 ELI5 问题评估中，最佳模型相对人工示范答案的偏好率为 56%，事实准确性相近；模型在 TruthfulQA 上优于 GPT‑3，但仍落后于人类，陌生问题与不可靠来源仍是挑战。

**阅读价值：**为构建带检索与引用的问答系统、设计可核查的人类反馈流程提供研究参考。

**证据与限制：**偏好率不等于事实正确率，训练分布内表现不能代表陌生场景；引用可能来自不可靠或被选择性挑选的来源，也可能使错误答案显得更权威。

[原文](https://openai.com/index/webgpt)
