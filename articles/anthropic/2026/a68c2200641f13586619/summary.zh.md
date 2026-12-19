---
article_id: a68c2200641f13586619
source_content_hash: 5310dbd2086028c269771e742e8efe7da19563571ca67bc488710f22540405da
generated_at: '2026-12-19T06:30:27+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 5310dbd2086028c26977
source_anchor: agree on targets, find your biggest bottleneck, and fix it with one
  team.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:30:26+00:00'
  source_content_hash: 5310dbd2086028c269771e742e8efe7da19563571ca67bc488710f22540405da
  reading_scope: full_text
---

# AI 原生软件开发生命周期入门路径：前提条件与三个步骤

该博客是 Anthropic 对其 AI 原生 SDLC playbook 的续篇，回答企业“如何开始”的问题。前提条件包括：团队每周在真实工作中使用 Claude Code、Agent 可读取代码库与工单系统、会话遥测导出到已有监控系统、先给 Agent 设置沙盒限制（Anthropic 内部沙盒使权限提示减少 84%）、一条命令可运行测试与构建、并指定 DRI 负责人与高管支持者。随后分三步推进：先就一个速度指标和一个质量指标对齐目标并划分探索/常规/关键三类风险等级，再测量从计划到维护各阶段的等待时间找出最长瓶颈，最后用一个团队按“手动提示→影子模式→自动化”的渐进方式修复该瓶颈，与基线对比后再扩展到更多团队。

**阅读价值：**为工程、安全与发布负责人提供可直接落地的起步清单：六项前提检查表、各阶段耗时测量表、crawl/walk/run 三级成熟度对照与常见问题解法、30 天试点结果四象限判断方法，以及遗留代码库、大型 monorepo、跨团队变更等常见问题的应对建议。

**证据与限制：**内容基于 Anthropic 内部实践及其与部分企业的合作经验，属于官方方法论文而非独立研究；文中效率数字（如 revert 率下降 40%、沙盒减少 84% 权限提示）为 Anthropic 或客户自报数据；PR Steward、Claude Approvals、Claude Security 等功能当时处于 beta，Claude Ship 不支持零数据保留、HIPAA 配置或客户管理密钥，具体可用性以官方文档为准。

[原文](https://claude.com/resources/articles/the-path-to-an-ai-native-sdlc-where-and-how-to-start)
