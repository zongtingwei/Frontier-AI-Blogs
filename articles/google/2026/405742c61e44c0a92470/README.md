# Google DeepMind 安全监督代理：AI agent 实时安全防护的早期评估

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-21

博客介绍 Google DeepMind 的内置安全监督代理，采用混合防御方式：多数决策在代码中完成，仅在需要时调用 AI 进行针对性检查，并结合 Open Source Insights 等工具拦截已知恶意代码、追踪会话内数据来源。它检查 agent 的真实多步骤操作，常规操作静默放行，威胁设计为自动拦截，高风险操作（如向陌生站点发送数据）设计为暂停等待批准或直接停止。官方报告称在对抗测试和第三方评测中，攻击成功次数比纯 AI 监控少约 4 倍、比仅有现有防护少近 3 倍，且 Google 内部近 99% 的操作不被中断。

### 用途

了解如何用规则代码加选择性 AI 调用构建 agent 执行时防护层，可作为设计 prompt injection 防御和安全审批机制的参考架构。

### 证据与限制

结果来自 Google 自报的部署数据、对抗测试与第三方评测，属早期评估而非成熟产品；官方明确表示没有任何单一防护能阻止所有攻击。

[原文](https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents)
