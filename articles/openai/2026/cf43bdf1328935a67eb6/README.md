# Ollive AI 用 Decisions API 和 Codex 监控 AI 代理合规

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-14

博客介绍 Ollive AI 为美国医疗和法律行业构建“AI 责任保险层”，通过 Decisions API 将合同条款与监管要求转成规则，逐条核查代理对话是否越界，例如 healthcare 演示中代理未验证来电者身份就读出 member ID。开发者可接入 Codex 定位违规对话轮次、加入身份验证修复，并在上线前发送三次模拟通话测试。在一次试点中，基于 Decisions API 的系统比客户内部评测准确率高 8%，并标记了潜在监管违规。

### 用途

展示如何将合规要求转化为可逐条判定的规则检查，以及用 Codex 追踪违规来源并做模拟通话回归测试的流程，可为 AI 代理合规监控方案设计提供参考。

### 证据与限制

准确率对比来自单一客户试点、由公司自报，未公开评测细节；healthcare 场景为演示，非真实临床或监管结果；产品能力以博客发布时的官方报告为准。

[原文](https://openai.com/business/customer-stories/ollive-ai-decisions-api)
