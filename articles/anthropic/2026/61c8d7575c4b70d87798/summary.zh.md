---
article_id: 61c8d7575c4b70d87798
source_content_hash: d69d1da64e2afc2e93153e98dd7ffda5861541829ab59705966d0bda6110e485
generated_at: '2026-12-04T12:16:54+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: d69d1da64e2afc2e9315
source_anchor: toggle /diff in Claude Code to open a panel beside the
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:54+00:00'
  source_content_hash: d69d1da64e2afc2e93153e98dd7ffda5861541829ab59705966d0bda6110e485
  reading_scope: full_text
---

# Claude Code 新增差异面板

博客介绍，在 Claude Code 全屏模式中切换 `/diff`，可在对话旁打开面板，随着 Claude 编辑实时显示未提交的更改。用户无需切换窗口或运行 `git diff`，即可边生成边审查操作，并尽早发现错误方向。

**阅读价值：**便于在编码过程中及时检查实际改动，减少偏离预期后继续生成所造成的返工。

**证据与限制：**面板展示的是未提交差异，且说明限于全屏模式；差异可见不代表代码正确，仍需测试和人工审查。

[原文](https://claude.com/changelog/claude-code-diff-panel)
