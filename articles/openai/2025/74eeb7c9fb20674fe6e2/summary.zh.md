---
article_id: 74eeb7c9fb20674fe6e2
source_content_hash: 5572a427e4dde6891dbebdc46c9b1f4b90820f701d8d8c37ce14dfc55273f0f3
generated_at: '2026-11-13T07:32:49+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 629771e6711d5d
source_anchor: CUA processes raw pixel data to understand what’s happening on the
  screen
validation: schema, Chinese text, exact source anchor, source version
---

# Computer-Using Agent：通过图形界面操作计算机

文章介绍支撑 Operator 的 CUA，将 GPT‑4o 视觉能力与强化学习推理结合，在截图感知、规划和鼠标键盘操作之间循环，无需专用接口即可执行数字任务。官方报告其在 OSWorld、WebArena 和 WebVoyager 上的成功率分别为38.1%、58.1%和87%，并展示提示细节对可靠性的影响，以及针对滥用、误操作和网页攻击的分层防护。

**阅读价值：**适合了解通用图形界面代理的实现机制、评测口径，以及环境反馈、人工确认和安全监测的设计作用。

**证据与限制：**复杂计算机任务表现仍低于人类，陌生界面和文本编辑容易失败；示例仅有少量试验，成功率依赖提示、任务和步数预算，不能推广到任意软件。

[原文](https://openai.com/index/computer-using-agent)
