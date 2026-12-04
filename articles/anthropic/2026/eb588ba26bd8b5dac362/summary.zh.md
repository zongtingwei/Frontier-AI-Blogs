---
article_id: eb588ba26bd8b5dac362
source_content_hash: c2518786a6fe9323a2bef4d3034a7e14b93b510716feb5e7a4c39d238e451fb5
generated_at: '2026-12-04T12:16:17+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: c2518786a6fe9323a2be
source_anchor: It takes findings from your existing scanners as a SARIF file
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:16+00:00'
  source_content_hash: c2518786a6fe9323a2bef4d3034a7e14b93b510716feb5e7a4c39d238e451fb5
  reading_scope: full_text
---

# Claude Security 插件支持安全发现分流

博客介绍，Claude Code 的 Claude Security 插件可读取现有扫描器的 SARIF 结果，逐条核查并按修复顺序返回其判断有效的发现，也支持仓库攻击面分析和 GitHub Actions 拉取请求审查。审查需 GitHub.com 的 GitHub 托管 Linux runner，以及 Claude API 或第三方提供商访问，不能用 Claude 订阅登录。插件当时可运行于付费计划、Claude API、Amazon Bedrock、Google Cloud Agent Platform 或 Microsoft Foundry；Pro 需先在 `/config` 开启动态工作流。

**阅读价值：**可用于整理已有扫描结果、分析攻击面并辅助拉取请求安全检查；在 Claude Code 执行 `/plugin install claude-security@claude-plugins-official` 安装，拉取请求审查还需添加工作流文件。

**证据与限制：**应检查被插件拒绝的结果，只使用可信来源的列表。仅在信任所有可推送者的仓库启用审查，因为拉取请求中的文本或代码可能操纵扫描、执行代码并使用任务凭据，公开仓库结果还可能披露现存漏洞。默认来自 fork 的拉取请求会使任务失败；示例工作流中 Dependabot 请求和本仓库分支的草稿请求在就绪前不扫描。补丁须人工审查和应用。分流及攻击面分析计入使用量，拉取请求审查计入任务凭据所属账户。

[原文](https://claude.com/changelog/claude-security-plugin-triages-findings)
