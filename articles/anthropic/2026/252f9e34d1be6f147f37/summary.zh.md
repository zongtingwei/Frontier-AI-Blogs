---
article_id: 252f9e34d1be6f147f37
source_content_hash: f7cc0dc35f7bcf8f9c0ef9d298013ca4ef741f4a7ae75fe094f4333332b6d70c
generated_at: '2026-12-04T12:16:34+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: f7cc0dc35f7bcf8f9c0e
source_anchor: Claude Code now reads `AGENTS.md` instead. If your team
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:33+00:00'
  source_content_hash: f7cc0dc35f7bcf8f9c0ef9d298013ca4ef741f4a7ae75fe094f4333332b6d70c
  reading_scope: full_text
---

# Claude Code 在无 CLAUDE.md 时读取 AGENTS.md

博客介绍，项目没有 `CLAUDE.md` 时，Claude Code 当时会改为读取 `AGENTS.md`。团队若用同一份说明文件支持多个编码工具，就无需再保留第二份副本，成员首次打开项目也无需额外设置。

**阅读价值：**便于复用跨编码工具的项目说明，可在 `/config` 的 Project instructions 中更改此行为。

**证据与限制：**需要 Claude Code 2.1.277 或更高版本；在 Amazon Bedrock 或关闭遥测等部分环境中，需要 2.1.281 或更高版本。

[原文](https://claude.com/changelog/claude-code-reads-agents-md)
