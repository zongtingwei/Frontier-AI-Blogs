---
article_id: 7650434a4f67c7bd11fa
source_content_hash: f371dc88f4b909185c362e9d215f6d92b2988ff317bb95864b84cfc1a83221a3
generated_at: '2026-12-04T12:16:54+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: f371dc88f4b909185c36
source_anchor: describe agents, environments, skills, memory stores, and deployments
  in files in
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:54+00:00'
  source_content_hash: f371dc88f4b909185c362e9d215f6d92b2988ff317bb95864b84cfc1a83221a3
  reading_scope: full_text
---

# ant apply：以代码方式管理智能体

博客介绍，`ant` CLI 1.30.0 版新增 `ant apply`：可在仓库文件中描述智能体、环境、技能、记忆存储和部署，运行命令后审批其输出的计划，使智能体变更进入与代码相同的审查流程。命令会写入 `claude-lock.json` 锁文件；提交该文件后，后续在本机或 CI 中运行会更新相同资源，而非新建资源。

**阅读价值：**适合将智能体配置纳入版本控制、代码审查和 CI，减少不同执行环境重复创建资源的问题。

**证据与限制：**仅为功能简介，未给出文件语法、完整配置示例、迁移步骤或错误恢复方式。

[原文](https://claude.com/changelog/ant-apply)
