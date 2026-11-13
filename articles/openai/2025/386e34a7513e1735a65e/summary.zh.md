---
article_id: 386e34a7513e1735a65e
source_content_hash: a4c58fadadfd4b7165e1a45d2765819527dbe1d2f35275cfe980cb1aab065f6d
generated_at: '2026-11-13T07:32:51+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 2d5464796db6dc
source_anchor: Deep research is a new agentic capability that conducts multi-step
  research on the internet for complex tasks.
validation: schema, Chinese text, exact source anchor, source version
---

# Deep research 系统卡：联网研究代理的发布前安全工作

文章概述 deep research 发布前的安全工作，包括外部红队、准备度评估和风险缓解。当时该功能基于针对浏览优化的早期 o3，可多步检索与分析网页、图片和 PDF，读取用户文件并执行 Python 分析数据。评估重点包括提示注入、隐私和代码执行等风险，四项准备度评级均为中等；扩大开放前还进行了额外人工探查和自动测试。

**阅读价值：**为评估联网研究代理提供风险清单，尤其适合关注外部网页指令、公开个人信息和代码执行带来的增量风险。

**证据与限制：**输入是系统卡介绍，未给出具体攻击成功率、缓解效果或测试覆盖率；中等评级与发布前测试不意味着这些风险已被消除。

[原文](https://openai.com/index/deep-research-system-card)
