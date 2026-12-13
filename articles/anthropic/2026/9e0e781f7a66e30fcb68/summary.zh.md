---
article_id: 9e0e781f7a66e30fcb68
source_content_hash: 011b1160c87d07a42cc5b8b5ae86e432788aa2c7581e4f34ceb64677fb35cecc
generated_at: '2026-12-13T12:35:07+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 011b1160c87d07a42cc5
source_anchor: Dynamic workflows execute a javascript file with a few special functions
  that help spawn
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:35:07+00:00'
  source_content_hash: 011b1160c87d07a42cc5b8b5ae86e432788aa2c7581e4f34ceb64677fb35cecc
  reading_scope: full_text
---

# Claude Code 动态工作流：让模型即时编写自己的多智能体 harness

博客介绍 Claude Code 上线的动态 workflows 功能：Claude 可即时编写并执行一个 JavaScript 文件，通过特殊函数生成和协调带独立上下文窗口的 subagents，并可选择模型与是否使用独立 worktree，中断后可恢复。作者指出默认单上下文 harness 在长任务中易出现懒惰收尾、自偏好偏差和目标漂移三类失败，而工作流通过隔离与对抗验证缓解这些问题，并总结了分类路由、扇出合成、对抗验证、锦标赛、循环生成等常用模式，附调试、分类处理、简历排序、深度研究等示例。官方提示其 token 消耗显著更高，适合复杂高价值任务。

**阅读价值：**帮助用户判断何时值得为 Claude Code 任务创建动态工作流、如何用触发词和详细提示引导 Claude，以及如何将工作流存入 ~/.claude/workflows 或通过 skill 共享复用。

**证据与限制：**动态工作流为刚上线的功能，最佳实践仍在发展中；官方承认并非每个任务都需要，token 用量可能显著增加。文中 Bun 从 Zig 重写为 Rust 等案例来自外部开发者分享，本文未给出系统评测数据。

[原文](https://claude.dev/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code)
