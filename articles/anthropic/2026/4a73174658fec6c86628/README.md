# Claude Code 推出动态工作流

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-05-28

文章介绍 Claude Code 动态工作流：通过编排脚本拆解任务、并行调度数十至数百个子代理，再以独立审查和反驳检查汇总结果，支持长时间运行及中断续接。官方以 Bun 从 Zig 迁移至 Rust 为例，报告从首次提交到合并历时11天，既有测试套件通过率为99.8%，但当时尚未投入生产。文章同时提示其用量显著高于普通会话。

### 用途

适合了解大型迁移、全库缺陷排查和多轮验证的编排方式，并据此选择范围明确的试点任务、估算资源开销。

### 证据与限制

Bun 数据属于单一案例，测试通过不等于行为完全等价或生产可靠；文章未提供系统性对照评测，套餐和启用方式仅代表当时说明。

[原文](https://claude.com/resources/articles/introducing-dynamic-workflows-in-claude-code)
