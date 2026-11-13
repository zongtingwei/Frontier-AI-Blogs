---
article_id: 964b2068a9218737f13d
source_content_hash: 93a5fbf8f818b761a3ccf4aec038e0d9a9136f3249fe6c9c0dbf6938397c1ee6
generated_at: '2026-11-13T15:01:03+00:00'
language: zh-CN
method: api_reading
generator: k3.1-pro-highspeed
batch_id: 93a5fbf8f818b761a3cc
source_anchor: At a high level, we built safeguards in largely the same way
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T15:01:03+00:00'
  source_content_hash: 93a5fbf8f818b761a3ccf4aec038e0d9a9136f3249fe6c9c0dbf6938397c1ee6
---

# GPT-Live-1.1 系统卡：语音安全与对齐评测

报告介绍 GPT-Live-1.1 与 GPT-Live-1.1 Quip 两款全双工语音模型，分别作为 GPT-Live-1 和 GPT-Live-1 mini 的后续版本，可持续监听并回应停顿、打断和语速变化。训练数据包括公开网络、第三方合作及用户或人工训练者提供的信息，并采用个人信息过滤和安全分类器。生产语音安全评测使用经隐私处理、转录的真实用户音频，报告显示新版与前代总体相当且无统计显著退步；例如 GPT-Live-1.1 在性内容、心理健康类别分别为 0.81，前代为 0.77、0.78。合成语音评测针对政策边界和罕见困难场景，GPT-Live-1.1 在性内容、心理健康、情感依赖和血腥内容上出现统计显著退步，其中心理健康由 0.70 降至 0.63。对齐评测中，两版在遵守环境警告方面略有退步；编码受阻披露和搜索工具失效测试则各有小幅优劣。报告认为，在不委派任务时，两模型在生化、网络安全和 AI 自我改进类别均不可能达到 High；当时其独立工具访问受限且不能执行代码。

**阅读价值：**可用于了解全双工语音系统的安全评测设计、生产与合成测试的互补关系，以及模型升级中仍需追踪的具体风险类别；对齐测试和 Preparedness Framework 部分可为部署前风险复核提供参考。

**证据与限制：**结果来自 OpenAI 当时的官方评测。生产与合成集均为刻意设置的困难测试，未按真实流量加权，分数不代表实际使用中的安全表现；合成集高分也未必能迁移到生产行为。部分对齐测试未启用系统级防护或标准开发者提示，语音安全分数亦未计入 Trusted Contact、危机热线和家长控制等干预。报告未提供图中对齐失败率数值，并表示部分退步原因仍需研究。

[原文](https://deploymentsafety.openai.com/gpt-live-1-1/gpt-live-1-1.pdf)
