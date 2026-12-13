---
article_id: f0027bbb293c4cdfdb4e
source_content_hash: f1c69a0f7efdf58d6b208653a5979d6eadd9a85e33462e11d510e4c68db89468
generated_at: '2026-12-13T12:38:29+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f1c69a0f7efdf58d6b20
source_anchor: Increased eval accuracy from 25% to 85% after switching to the Claude
  Agent SDK
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:38:29+00:00'
  source_content_hash: f1c69a0f7efdf58d6b208653a5979d6eadd9a85e33462e11d510e4c68db89468
  reading_scope: full_text
---

# OffDeal 用 Claude Agent SDK 构建 M&A 并购顾问代理 Archie

AI 投行 OffDeal 将 12 个以上独立代理工作流整合为基于 Claude Agent SDK 的单一通用代理 Archie，连接 20 多个数据源，覆盖从获客、买方搜寻到尽调的整个交易生命周期。切换 SDK 后内部评测准确率从 25% 升至 60%，再经 MCP 设计与提示词优化达到 85%，上下文溢出导致的 API 调用失败降为零。买方搜寻代理可自主运行最长 4 小时，用 10 种搜寻方法筛选潜在收购方，成本约 200 美元，而传统分析师团队需一周以上、成本超 12000 美元。

**阅读价值：**了解如何用 subagent 编排、自动压缩和模块化"技能"架构管理超长上下文的复杂代理应用；为金融、尽调等需处理亿级 token 场景的团队提供从多工作流整合到非工程师也能构建技能的具体参考。

**证据与限制：**数据来自厂商官方客户案例，评测分数为内部基准（跨复杂定性定量指标的综合分，非简单通过率），效果数据为该公司自报，未经验证；结果与其业务形态、MCP 设计和提示词投入相关，不保证其他场景可复制。

[原文](https://claude.com/customers/offdeal)
