---
article_id: 6082ca4d94ff35bf8692
source_content_hash: 3bc6e5b395ca1e3427b5d5b7f0c12aff792301582cf3226e957377d979de2dab
generated_at: '2026-12-13T12:39:23+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 3bc6e5b395ca1e3427b5
source_anchor: more agent sessions are now kicked off by automations than by humans
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:39:22+00:00'
  source_content_hash: 3bc6e5b395ca1e3427b5d5b7f0c12aff792301582cf3226e957377d979de2dab
  reading_scope: full_text
---

# Office Hours 对话：Ramp 如何面向未来模型构建智能体工作流

这是 Anthropic 的 Office Hours 访谈实录，Boris Cherny 与 Ramp 的 CTO Rahul Sengottuvelu 和 Staff Software Engineer Austin Ray 对谈。Ramp 介绍其智能体实践：Inspect 代理可接入 GitHub、Linear、Slack、Datadog 等工具处理支持工单和修复问题，更多会话现在由自动化而非人类触发；博客介绍其 On-call Assistant 自2月底或3月起在每个事故上运行并输出根因分析。Boris 分享用动态工作流将 CI 时间从18分钟P50降至6分钟P50的经历，双方讨论了循环与动态工作流的区别、最小权限防护，以及“为3到6个月后的模型构建”而非为当前模型构建的理念。

**阅读价值：**为企业引入编码智能体提供具体参考：包括声明式提示、只读服务密钥与多层防护、以单条正确 trace 分析代替聚合基准、不设个人 token 预算以鼓励实验，以及去中心化的智能体构建文化等可借鉴的组织做法。

**证据与限制：**内容为企业自述经验与访谈对话，效率提升（如 CI 时间缩短）来自受访者自报，未经独立验证；Fable 模型的测试结果属个人使用体验，非正式评测；具体工具（Inspect、Glass 等）为 Ramp 内部系统，博客介绍时的情况不代表普遍适用。

[原文](https://claude.com/customers/ramp-boris-office-hours)
