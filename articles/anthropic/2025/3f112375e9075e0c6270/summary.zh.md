---
article_id: 3f112375e9075e0c6270
source_content_hash: e2a82d0386528aa7fab3af36fa0827f18c523d2d023038743897b1b000374797
generated_at: '2026-11-13T06:33:38+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: fafc6f2b09b62a
source_anchor: In preliminary testing with synthetic data, we achieved a 94.8% detection
  rate for nuclear weapons queries
validation: schema, Chinese text, exact source anchor, source version
---

# 为 AI 开发核安全防护措施

文章介绍 Anthropic 与美国国家核安全管理局及能源部国家实验室合作，利用专家提供的风险指标构建分类器，区分核武器相关风险对话与正常核能、医学和政策讨论。官方报告，初步合成数据测试的检出率为94.8%、总体准确率为96.2%，且未出现误报。当时系统已实验性监测部分 Claude 流量；真实对话中仍有误报，结合分层摘要提供的上下文后可纠正部分判断。

**阅读价值：**为敏感领域的安全监测提供参考：用可共享的专家指标和合成数据开展联合验证，再结合跨对话上下文改进判断。

**证据与限制：**量化指标来自初步合成测试，不能代表真实流量表现；实际部署效果主要由案例说明，检出的风险内容包括内部红队测试，并不等于已阻止真实核扩散。

[原文](https://www.anthropic.com/research/nuclear-safeguards-for-ai)
