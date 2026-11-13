---
article_id: 4f916dd940512f5ba390
source_content_hash: d033c7b19b09c66f7c4d80e8fad4f6439cfb01722b70eedadf557e17af8368de
generated_at: '2026-11-13T06:52:42+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: ece56581aedb48
source_anchor: the Moderation endpoint assesses whether the content is sexual, hateful,
  violent, or promotes self-harm
validation: schema, Chinese text, exact source anchor, source version
---

# 更新内容审核工具

文章介绍当时推出的 Moderation 接口，通过基于 GPT 的分类器判断文本是否涉及色情、仇恨、暴力或鼓励自伤，帮助开发者辅助人工监督并减少应用滥用。官方同时发布方法论文和带有相关类别标注的 Common Crawl 评测数据，并以虚拟角色服务 Inworld 为应用例子。当时免费审核范围覆盖 OpenAI API 生成的内容，不支持第三方流量监测。

**阅读价值：**适合了解通过统一 API 接入文本审核的思路，以及寻找内容审核方法和评测数据的研究入口。

**证据与限制：**正文没有给出准确率、延迟或误判数据，“更快、更准确”属于官方描述；分类审核不保证消除所有不当内容，免费范围也只是当时政策。

[原文](https://openai.com/index/new-and-improved-content-moderation-tooling)
