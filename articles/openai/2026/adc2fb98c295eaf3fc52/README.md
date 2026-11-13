# 将 Codex 作为平台：基于开放智能体执行框架构建应用

[OpenAI 文章索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-08-19

文章介绍 Codex 开源执行框架如何管理上下文、工具调用、执行事件、沙箱与审批，让开发者把智能体嵌入现有业务界面。文中区分 codex exec、SDK 和 app-server 的集成用途，并用虚构物流应用 Relay 演示通过 MCP 获取业务数据、比较方案及在人工批准后修改记录。应用负责业务规则、数据和界面，框架提供持续运行的智能体循环。

### 用途

帮助产品和工程团队选择脚本任务、程序化工作流或持久交互应用的集成层，并参考业务上下文、工具权限与人工审批的职责划分。

### 证据与限制

开源范围是执行框架和集成接口，模型访问及托管服务另行提供；Relay 使用虚构数据，文中基准提升和企业试点效率也不能直接外推到其他工作流。

[原文](https://developers.openai.com/blog/codex-as-a-platform)
