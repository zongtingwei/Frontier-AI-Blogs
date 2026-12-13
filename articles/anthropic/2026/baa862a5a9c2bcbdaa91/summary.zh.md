---
article_id: baa862a5a9c2bcbdaa91
source_content_hash: b63656a75cbdc6942081a48780f015284cd4c43993a326aa428763ce32af7e9c
generated_at: '2026-12-13T12:33:43+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: b63656a75cbdc6942081
source_anchor: higher effort is best for tasks with lots of hidden edge cases
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:33:43+00:00'
  source_content_hash: b63656a75cbdc6942081a48780f015284cd4c43993a326aa428763ce32af7e9c
  reading_scope: full_text
---

# Claude Code 使用指南：如何选择 effort 等级

作者结合对 Opus 5.5 与 Fable 5.1 的自测和对 Terminal-Bench 3.0 的分析，解释 effort 等级的实际作用：更高 effort 让模型做更多验证、边界条件测试和自主判断，消耗更多 token 与时间。博客给出经验法则——低 effort 用于头脑风暴和快速草图，中等用于常规功能开发，高用于需验证或有边界情况的任务（如存量代码 bug 修复），max 用于完全自主解决困难问题（如安全漏洞排查）。博客还建议一个工作流：让模型先访谈需求、低 effort 实现、高 effort 验证。

**阅读价值：**帮助 Claude Code 用户按任务类型选择 effort 等级、平衡 token 成本与产出质量；文中基于 Terminal-Bench 3.0 的失败类型分析和具体任务示例（如 html-js-filter 从 1/5 提升到 5/5）可用于判断哪些任务值得投入更高 effort。

**证据与限制：**数据来自作者自己的内部运行，每任务 5 次尝试，Fable 5.1 关闭了生产安全干预且安全任务无网络访问，与公开排行榜和发布帖的数字不一致；示例部分为玩具任务，结论属个人经验与基准测试观察，非受控研究。

[原文](https://claude.dev/blog/spending-your-effort)
