---
article_id: 9a0aa0e71b450c03e243
source_content_hash: 46df13025d4329ee1ddfa85a3351d966faf9d6b84d5918bd9b723299e4569546
generated_at: '2026-11-18T03:10:34+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 46df13025d4329ee1ddf
source_anchor: the vast majority of our code (~90%) is written and
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-18T03:10:34+00:00'
  source_content_hash: 46df13025d4329ee1ddfa85a3351d966faf9d6b84d5918bd9b723299e4569546
  reading_scope: full_text
---

# Claude Code 团队的代码验证方法解析

博客介绍 Claude Code 团队约 90% 代码由 Claude 编写和审查的背景下，如何用验证循环让代理以证据自检。文章详述三类测试的取舍：端到端测试（配合 CDP、模拟器等真实运行系统）、属性测试（用 fast-check、Hypothesis 等库生成边界输入）、差分测试（迁移场景下对比新旧系统输出）。还介绍团队的实践：verify 技能、39 项可靠性清单、REVIEW.md、commit 验证标记与门控，以及用回退率和事故重放评估审查系统。

**阅读价值：**可直接借鉴其测试类型选择原则和流水线配置方法，如把验证规则放在不可被改动修改的分支、先跑廉价检查、用失败轮次决定何时引入人工，适合搭建多代理并行开发工作流。

**证据与限制：**内部数据（如 90% 代码由 Claude 审查、10 分成功率提升）为官方自报，未附独立评测；经验来自 Claude Code 团队自身仓库与工作流，迁移到其他团队需自行适配。

[原文](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification)
