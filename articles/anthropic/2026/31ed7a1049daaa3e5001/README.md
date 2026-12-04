# Claude Enterprise 项目标签按成本代码归集支出

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-06

博客介绍，Claude Enterprise 的项目标签可按财务团队已有的 charge code 或 client-matter number 等代码报告支出：Owner 在 Organization settings 创建标签，可编辑项目的人设置标签值，再在 Usage 的 Spend by project 中按标签分组查看。标签覆盖项目内的 chat 和 Cowork；终端或桌面版 Claude Code 则需在 `settings.json` 中将项目 ID 填为 `attributionProject`。该测试功能当时已为符合条件的组织开启，但 Claude Code 网页版、Claude in Slack、Claude in Chrome 和 Claude API 不在覆盖范围内，项目外工作及此前支出也不会被标记，因此需在工作开始前设置。

### 用途

可将 Claude 使用成本映射到企业现有财务或客户事项代码，用于按项目归集和核对支出，并明确 Claude Code 所需的项目归因配置。

### 证据与限制

网页版 Claude Code、Slack、Chrome 和 API 等产品不覆盖，历史及项目外支出不能补标。HIPAA 配置、客户管理密钥、零或最低数据保留，以及数据存储在美国以外的部分组织当时被排除。

[原文](https://claude.com/changelog/project-tags)
