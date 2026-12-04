# /auto-mode-setup 扩展至多家云平台

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-10-19

博客介绍，当时 /auto-mode-setup 已支持 Amazon Bedrock、Google Cloud 和 Microsoft Foundry 上的会话，也支持 Claude apps gateway 之后及关闭遥测的场景。该引导式设置会读取项目及其中近期会话，起草 autoMode.environment 条目，告知分类器受信任的代码库、存储桶和域名；接受草稿后，Claude Code 会写入 ~/.claude/settings.json。

### 用途

可减少手工编写环境信任配置，并将自动模式设置流程用于更多云部署和关闭遥测的会话。

### 证据与限制

配置由系统根据项目和近期会话生成草稿，仍需用户接受；原文未说明草稿准确率或这些信任条目的安全审查结果。

[原文](https://claude.com/changelog/auto-mode-setup-on-cloud-providers)
