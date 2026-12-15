---
article_id: e9c6b6d4486520e1df40
source_content_hash: 5fa7625a2daeeec3136ebf888dbeb239c3206606ae4a753701e5c07fb689b000
generated_at: '2026-12-15T03:52:58+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 5fa7625a2daeeec3136e
source_anchor: Claude then reads the first message of each new chat to choose the
  model
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-15T03:52:57+00:00'
  source_content_hash: 5fa7625a2daeeec3136ebf888dbeb239c3206606ae4a753701e5c07fb689b000
  reading_scope: full_text
---

# Claude Enterprise 推出 Auto 模型路由器（beta）

博客介绍 Claude Enterprise 的模型路由器 Auto：管理员开启后，Claude 读取每个新对话的第一条消息，在 Haiku 5.5、Sonnet 5.5 和 Opus 5.5 中选择模型并设定 effort 级别，选定后对话一般保持该模型以复用提示缓存。Anthropic 测试中 Auto 整体成本大致中性，但此前默认用较小模型的组织成本略升。Auto 为自愿开启，开启后将覆盖三款模型的使用限制，且不支持零数据保留、HIPAA 配置等部分组织。

**阅读价值：**帮助企业管理员了解 Auto 的模型匹配规则、成本影响、Analytics 中的效果度量方式及访问限制，用于评估是否在企业内启用。

**证据与限制：**成本数据来自 Anthropic 内部测试，因组织而异；功能处于 beta，模型匹配规则可能随新模型发布变化。

[原文](https://claude.com/resources/articles/auto-model-router)
