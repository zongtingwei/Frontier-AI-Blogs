---
article_id: 0e248826b5362f031397
source_content_hash: d2bb0baf77d4d3a77007255dac8ff7ece9b76ec5f1fbd4734b6ea48a6cb25ba7
generated_at: '2026-12-11T03:01:27+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: d2bb0baf77d4d3a77007
source_anchor: Auto mode reduces permission prompts but doesn't guarantee safety
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-11T03:01:26+00:00'
  source_content_hash: d2bb0baf77d4d3a77007255dac8ff7ece9b76ec5f1fbd4734b6ea48a6cb25ba7
  reading_scope: full_text
---

# Claude Code 云端会话支持调用本地工具

博客介绍，当 Claude 桌面应用在本机打开并保持连接时，Claude Code 云端会话当时可处理本机文件并运行命令。用户需在桌面应用中开启并确认“Let cloud sessions run commands here in auto mode”，且先启用“Let your phone and claude.ai start sessions here”。自动模式不会每次询问，但减少权限提示并不等于保证安全。

**阅读价值：**便于从云端会话继续操作本机开发环境，同时明确自动执行所需的设置与权限风险。

**证据与限制：**当时仅在 Pro、Max 和 Ultra 套餐的 macOS、Linux 上以研究预览提供；自动模式可在本机直接运行命令，且官方明确不保证安全。

[原文](https://claude.com/changelog/local-folders-in-cloud-sessions)
