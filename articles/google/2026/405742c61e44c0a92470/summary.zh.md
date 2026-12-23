---
article_id: 405742c61e44c0a92470
source_content_hash: 2b13d99687debcaafb226688e9afd54cfd8817e1783712527bb0174e7452a727
generated_at: '2026-12-23T01:39:07+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 2b13d99687debcaafb22
source_anchor: Routine work passes silently, detected threats are designed to be blocked
  automatically
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:39:07+00:00'
  source_content_hash: 2b13d99687debcaafb226688e9afd54cfd8817e1783712527bb0174e7452a727
  reading_scope: full_text
---

# Google DeepMind 安全监督代理：AI agent 实时安全防护的早期评估

博客介绍 Google DeepMind 的内置安全监督代理，采用混合防御方式：多数决策在代码中完成，仅在需要时调用 AI 进行针对性检查，并结合 Open Source Insights 等工具拦截已知恶意代码、追踪会话内数据来源。它检查 agent 的真实多步骤操作，常规操作静默放行，威胁设计为自动拦截，高风险操作（如向陌生站点发送数据）设计为暂停等待批准或直接停止。官方报告称在对抗测试和第三方评测中，攻击成功次数比纯 AI 监控少约 4 倍、比仅有现有防护少近 3 倍，且 Google 内部近 99% 的操作不被中断。

**阅读价值：**了解如何用规则代码加选择性 AI 调用构建 agent 执行时防护层，可作为设计 prompt injection 防御和安全审批机制的参考架构。

**证据与限制：**结果来自 Google 自报的部署数据、对抗测试与第三方评测，属早期评估而非成熟产品；官方明确表示没有任何单一防护能阻止所有攻击。

[原文](https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents)
