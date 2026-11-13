# 更新内容审核工具

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2022.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2022-08-10

文章介绍当时推出的 Moderation 接口，通过基于 GPT 的分类器判断文本是否涉及色情、仇恨、暴力或鼓励自伤，帮助开发者辅助人工监督并减少应用滥用。官方同时发布方法论文和带有相关类别标注的 Common Crawl 评测数据，并以虚拟角色服务 Inworld 为应用例子。当时免费审核范围覆盖 OpenAI API 生成的内容，不支持第三方流量监测。

### 用途

适合了解通过统一 API 接入文本审核的思路，以及寻找内容审核方法和评测数据的研究入口。

### 证据与限制

正文没有给出准确率、延迟或误判数据，“更快、更准确”属于官方描述；分类审核不保证消除所有不当内容，免费范围也只是当时政策。

[原文](https://openai.com/index/new-and-improved-content-moderation-tooling)
