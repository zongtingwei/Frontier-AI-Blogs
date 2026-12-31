# Greptile 使用 GPT-6 Astra 进行应用级 Bug 测试，并结合 Daybreak 与 Codex

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-10-26

博客介绍 Greptile 用 GPT-6 Astra 的计算机操作能力自动化测试拉取请求：启动开发服务器、将浏览器调整为 iPhone 尺寸视口并模拟用户操作，借助模型的视觉理解发现仅读代码难以察觉的问题（如按钮消失）。公司还通过 MCP 服务器向 Codex 提供其 Knowledge Base 文档，使生成代码遵循客户既有模式；团队以 AI 生成代码被回退的频率衡量效果，官方报告中称提供上下文后回退减少、节省推理成本。

### 用途

展示在代码审查之外对应用实际行为做自动化测试的具体流程，以及用 MCP 将内部代码文档接入 Codex 以减少返工的做法，可供构建代码审查与 QA 工具的团队参考。

### 证据与限制

回退率下降为 Greptile 自报的效果，未给出具体数据或对照实验；Daybreak 与 Ultrafast 部分仅为主观介绍，无技术细节和第三方验证。

[原文](https://openai.com/index/greptile-code-review-codex-astra)
