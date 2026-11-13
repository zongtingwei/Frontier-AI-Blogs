# Greptile 借助 GPT‑6 Astra 将缺陷检测拓展到代码审查之外

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-10-26

文章介绍 Greptile 利用 GPT‑6 Astra 的计算机操作与视觉理解能力，运行拉取请求对应的应用、调整浏览器视口并模拟用户流程，以发现仅阅读代码可能遗漏的界面问题。其知识库通过 MCP 向 Codex 提供代码库文档，帮助生成符合既有模式的代码；负责人称上下文能减少代码回退，并介绍了利用 Daybreak 加强安全防御的方向。

### 用途

为研发团队提供将代码审查、实际界面测试和代码库上下文结合的实践参考，也提示可用代码回退频率观察返工情况。

### 证据与限制

主要依据企业负责人陈述，未提供缺陷检出率、回退降幅或对照实验；Daybreak 的安全效果也缺少具体验证数据。

[原文](https://openai.com/index/greptile-code-review-codex-astra)
