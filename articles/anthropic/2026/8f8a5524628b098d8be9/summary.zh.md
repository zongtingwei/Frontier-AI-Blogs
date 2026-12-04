---
article_id: 8f8a5524628b098d8be9
source_content_hash: 5f38728fd28f01e6519cb8b508adf4b11b1e0de16976c35de63d6f31b19cca45
generated_at: '2026-12-04T12:16:32+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 5f38728fd28f01e6519c
source_anchor: It's a guided setup that teaches auto mode about your environment
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:32+00:00'
  source_content_hash: 5f38728fd28f01e6519cb8b508adf4b11b1e0de16976c35de63d6f31b19cca45
  reading_scope: full_text
---

# /auto-mode-setup 扩展至多家云平台

博客介绍，当时 /auto-mode-setup 已支持 Amazon Bedrock、Google Cloud 和 Microsoft Foundry 上的会话，也支持 Claude apps gateway 之后及关闭遥测的场景。该引导式设置会读取项目及其中近期会话，起草 autoMode.environment 条目，告知分类器受信任的代码库、存储桶和域名；接受草稿后，Claude Code 会写入 ~/.claude/settings.json。

**阅读价值：**可减少手工编写环境信任配置，并将自动模式设置流程用于更多云部署和关闭遥测的会话。

**证据与限制：**配置由系统根据项目和近期会话生成草稿，仍需用户接受；原文未说明草稿准确率或这些信任条目的安全审查结果。

[原文](https://claude.com/changelog/auto-mode-setup-on-cloud-providers)
