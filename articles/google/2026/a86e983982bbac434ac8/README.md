# Google Workspace 持续缓解间接提示注入攻击

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-04-02

博客介绍 Google Workspace with Gemini 如何持续应对间接提示注入（IPI）：通过人工和自动化红队测试、Google AI 漏洞奖励计划、公开攻击情报及漏洞目录发现并分类新攻击。团队使用 Simula 扩展合成攻击数据，生成速度提升 75%，再通过确定性策略、机器学习防御、LLM 提示工程和 Gemini 模型强化进行防护，并在 Gmail、Docs 等应用中以启用和停用防御的对照测试评估效果。

### 用途

可用于理解复杂 AI 应用的纵深防御流程，包括攻击发现、漏洞复现与归档、合成数据扩增、模型或策略更新，以及端到端的前后对照评测。

### 证据与限制

文中主要报告 Google 的内部安全流程和评测框架；75% 是合成数据生成速度提升的官方报告，不等同于攻击成功率下降幅度。效果来自模拟攻击和标准化资产测试，不能直接推断所有真实环境、应用或未来攻击的安全性。

[原文](https://blog.google/security/google-workspaces-continuous-approach-to-mitigating-indirect-prompt-injections)
