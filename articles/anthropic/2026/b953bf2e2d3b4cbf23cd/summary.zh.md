---
article_id: b953bf2e2d3b4cbf23cd
source_content_hash: b4b6dd342a10512e22bb92cd50bfa0161df061ad2f90d46a9ccf1e9b44c3dd0f
generated_at: '2026-12-04T12:17:38+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: b4b6dd342a10512e22bb
source_anchor: An overlay shows elapsed time, turns, and tokens as it goes
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:38+00:00'
  source_content_hash: b4b6dd342a10512e22bb92cd50bfa0161df061ad2f90d46a9ccf1e9b44c3dd0f
  reading_scope: full_text
---

# Claude Code 目标命令持续运行至条件达成

博客介绍，当时可通过 /goal 指定完成条件，例如所有测试通过，Claude Code 会持续循环直到条件满足，无需用户不断下达后续指令。运行中的浮层显示已用时间、轮次和 token 数量；该功能支持交互式会话、-p 和 Remote Control。

**阅读价值：**可将具有明确完成条件的重复跟进任务交给持续循环执行，同时通过浮层检查运行进度和 token 消耗。

**证据与限制：**完成条件需要用户明确指定；博客仅描述命令行为，未提供任务成功率、适用任务范围或资源上限。

[原文](https://claude.com/changelog/claude-code-goal-command)
