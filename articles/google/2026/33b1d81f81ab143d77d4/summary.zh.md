---
article_id: 33b1d81f81ab143d77d4
source_content_hash: bd55d115da4b6897ddc36e1df7776817dc66504ad1d1cafb0089c7ac1a726061
generated_at: '2026-11-16T11:21:34+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: bd55d115da4b6897ddc3
source_anchor: If your traffic exceeds your Priority limits, overflow requests are
  automatically served at the Standard tier
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:21:34+00:00'
  source_content_hash: bd55d115da4b6897ddc36e1df7776817dc66504ad1d1cafb0089c7ac1a726061
  reading_scope: full_text
---

# Gemini API 新增 Flex 与 Priority 推理服务层级

博客介绍使用统一同步端点的 Flex 和 Priority 服务层级：Flex 面向可容忍延迟的后台任务，以较低可靠性和更高延迟换取相较 Standard 低 50% 的价格；Priority 以溢价提供更高请求优先级和可靠性。Priority 流量超限时自动降至 Standard，响应标明实际服务层级。文中说明 Flex 将面向所有付费层级，Priority 将限于 Tier 2/3 付费项目，两者覆盖 GenerateContent 与 Interactions API。

**阅读价值：**可参考其任务分流方式，将后台摘要、数据补充等请求与实时交互请求配置到不同层级，并依据响应中的实际层级核对服务与计费。

**证据与限制：**Flex 的价格折扣伴随明确的可靠性和延迟取舍；原文未给出 Priority 的具体溢价、延迟指标或可用性保证，降级处理也不等于保持 Priority 服务质量。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/introducing-flex-and-priority-inference)
