# OpenAI o3 与 o4-mini 系统卡补充：Codex

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-05-16

这篇简短补充介绍 Codex 及其软件工程模型 codex-1，说明模型通过真实编码任务的强化学习训练，学习遵循指令、生成代码并迭代运行测试。按文中当时的配置，每个智能体在预装用户代码和开发环境的独立云容器中运行，设置完成后禁用网络；用户可核查日志与文件引用，并审阅、修改或导出代码差异。

### 用途

用于快速了解 Codex 的执行边界和结果核验方式，明确用户配置环境、智能体修改代码与人工验收之间的分工。

### 证据与限制

正文未包含完整安全评测或结果数据，不能替代完整系统卡；无网络访问是文中当时的配置，也不代表测试通过即可保证代码正确。

[原文](https://openai.com/index/o3-o4-mini-codex-system-card-addendum)
