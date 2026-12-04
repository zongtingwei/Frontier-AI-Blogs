# Claude Opus 4.8 快速模式停用安排

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-10-30

博客说明，Claude Opus 4.8 的快速模式将于 2026 年 11 月 30 日结束。此后，向 claude-opus-4-8 发送带 speed: "fast" 的请求会报错，未修改的相关应用将开始失败；继续使用快速模式需改用 claude-opus-5-5，并保留 speed: "fast"。

### 用途

维护相关请求的应用可据此提前更换模型标识，避免停用后调用报错。

### 证据与限制

迁移说明仅针对原文列出的模型和 speed: "fast" 请求，未提供其他模式或模型的兼容结果。

[原文](https://claude.com/changelog/fast-mode-opus-4-8-removal)
