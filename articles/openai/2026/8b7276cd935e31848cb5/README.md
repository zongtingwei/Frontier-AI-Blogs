# 模型里的“哥布林”比喻从何而来

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-04-29

OpenAI 回溯 GPT 系列频繁使用 goblin、gremlin 等比喻的现象，发现 Nerdy 个性虽仅占 2.5% 的回复，却贡献了 66.7% 的 goblin 提及。训练审计显示，鼓励该个性的奖励偏好含这些词的输出，相关表达又进入后续微调数据；证据提示这种风格向其他场景迁移，团队随后移除相关奖励、过滤训练数据，并在 Codex 中加入缓解指令。

### 用途

为排查模型语言习惯提供案例：将线上表现、条件化奖励、训练轨迹与生成数据复用链条结合审计，检查局部优化是否产生跨场景影响。

### 证据与限制

文章给出内部审计与训练趋势，跨场景迁移属于证据支持的解释，未提供完整受控消融结果；所述措施旨在降低异常表达，并未证明已完全消除。

[原文](https://openai.com/index/where-the-goblins-came-from)
