---
article_id: a9c488820a62ac4adcd9
source_content_hash: 0b8adfd33a907e0350f856ad62142a61b68594806ff1bf846b77b322cdea14f3
generated_at: '2026-12-31T05:26:16+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 0b8adfd33a907e0350f8
source_anchor: start a development server for a pull request, resize the browser to
  an iPhone-sized viewport
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-31T05:26:16+00:00'
  source_content_hash: 0b8adfd33a907e0350f856ad62142a61b68594806ff1bf846b77b322cdea14f3
  reading_scope: full_text
---

# Greptile 使用 GPT-6 Astra 进行应用级 Bug 测试，并结合 Daybreak 与 Codex

博客介绍 Greptile 用 GPT-6 Astra 的计算机操作能力自动化测试拉取请求：启动开发服务器、将浏览器调整为 iPhone 尺寸视口并模拟用户操作，借助模型的视觉理解发现仅读代码难以察觉的问题（如按钮消失）。公司还通过 MCP 服务器向 Codex 提供其 Knowledge Base 文档，使生成代码遵循客户既有模式；团队以 AI 生成代码被回退的频率衡量效果，官方报告中称提供上下文后回退减少、节省推理成本。

**阅读价值：**展示在代码审查之外对应用实际行为做自动化测试的具体流程，以及用 MCP 将内部代码文档接入 Codex 以减少返工的做法，可供构建代码审查与 QA 工具的团队参考。

**证据与限制：**回退率下降为 Greptile 自报的效果，未给出具体数据或对照实验；Daybreak 与 Ultrafast 部分仅为主观介绍，无技术细节和第三方验证。

[原文](https://openai.com/index/greptile-code-review-codex-astra)
