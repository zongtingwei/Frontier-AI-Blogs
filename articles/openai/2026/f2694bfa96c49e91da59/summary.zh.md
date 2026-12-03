---
article_id: f2694bfa96c49e91da59
source_content_hash: e506af289da7ea46a5cd9c7fd068360f49764c8f0602f1ae4673703fcd48fcd1
generated_at: '2026-12-03T01:53:06+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: e506af289da7ea46a5cd
source_anchor: with the right tools and access, it can find previously unknown security
  flaws and develop ways to exploit them across many well-protected systems
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-03T01:53:05+00:00'
  source_content_hash: e506af289da7ea46a5cd9c7fd068360f49764c8f0602f1ae4673703fcd48fcd1
  reading_scope: full_text
---

# OpenAI 将 Astra 评定为网络安全能力 Critical 级并介绍配套防护

OpenAI 官方博客宣布，经 Preparedness Framework 评估，Astra 达到 Critical 网络安全能力门槛，是其首个该级模型，可在无逐步人工指导下发现未知漏洞并构建利用链。评估显示 Astra 在 ExploitBench 得分 100%，在含 20 个 V8 高危漏洞的内部基准上以更少 token 实现更高任意代码执行率，评估中还发现两个零日漏洞（正通报维护者），并在加固浏览器和操作系统中构建了完整利用链。防护方面，Astra 拒绝 91.5% 的越狱网络请求（GPT‑5.6 Sol 为 59%），配合激活分类器、思维链监控和高风险用户更严格边界等分层措施；博客还介绍了 Hugging Face 事件后的训练暂停与基础设施加固，以及发布计划。

**阅读价值：**了解前沿模型网络攻击能力评级标准、Critical 阈值定义、分层防护设计（模型拒绝、系统分类器、错位监控）及部署限制安排，可供 AI 安全评估和治理研究参考。

**证据与限制：**数据来自 OpenAI 自报评估，Astra 结果基于 Daybreak Blue 访问而非默认生产配置；越狱拒绝率与 honeypot 测试为特定测试条件，非正常生产使用；安全防护效果为官方声明，缺乏独立验证；模型尚未发布，系统卡细节待公开。

[原文](https://openai.com/index/path-to-astra)
