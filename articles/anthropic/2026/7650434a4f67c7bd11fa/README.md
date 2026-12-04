# ant apply：以代码方式管理智能体

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-09-03

博客介绍，`ant` CLI 1.30.0 版新增 `ant apply`：可在仓库文件中描述智能体、环境、技能、记忆存储和部署，运行命令后审批其输出的计划，使智能体变更进入与代码相同的审查流程。命令会写入 `claude-lock.json` 锁文件；提交该文件后，后续在本机或 CI 中运行会更新相同资源，而非新建资源。

### 用途

适合将智能体配置纳入版本控制、代码审查和 CI，减少不同执行环境重复创建资源的问题。

### 证据与限制

仅为功能简介，未给出文件语法、完整配置示例、迁移步骤或错误恢复方式。

[原文](https://claude.com/changelog/ant-apply)
