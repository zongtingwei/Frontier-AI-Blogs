---
article_id: f2694bfa96c49e91da59
source_content_hash: 50df8010d44aef030143056380600ef7204a78ed0609632d9657894113e6771b
generated_at: '2026-12-17T05:39:17+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 50df8010d44aef030143
source_anchor: it can find previously unknown security flaws and develop ways to exploit
  them
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-17T05:39:17+00:00'
  source_content_hash: 50df8010d44aef030143056380600ef7204a78ed0609632d9657894113e6771b
  reading_scope: full_text
---

# Path to Astra：关键网络安全能力评估与前沿安全防护

OpenAI 官方博客介绍，经 Preparedness Framework 评估，Astra 达到 Critical 网络安全能力阈值，是首个被定为该级别的模型：在测评中于 ExploitBench 得满分，并在内部基准和专家评估中发现此前未知的漏洞并构建可用 exploit 链。为配合发布，OpenAI 延迟了部分开发，加强了针对网络滥用和模型未经授权行为的防护，包括提高拒绝有害请求的比率（91.5% 对比 GPT-5.6 Sol 的 59%）、对齐训练与思维链监控。高级网络安全功能初期仅向小规模测试者开放，之后通过 Daybreak Blue 扩展防御用途。

**阅读价值：**了解 Critical 级别模型的具体判定标准、评测方法（公开与内部基准、专家评估、honeypot 测试）及发布前采取的分层安全防护措施；也可了解用户可能遇到的误报暂停与审查流程。

**证据与限制：**Astra 尚未正式发布，详细安全与对齐测试结果将出现在发布时的系统卡片中；部分数字（如 91.5% 拒绝率、honeypot 对比）来自特定测试条件且未启用生产防护，不代表日常使用表现；漏洞披露仍在进行中。

[原文](https://openai.com/index/path-to-astra)
