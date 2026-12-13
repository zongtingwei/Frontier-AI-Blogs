---
article_id: 7f293ab6c45e83f59c3c
source_content_hash: f142ed7c518c391e35ebb410af857069381758615584ffd12558e801de81cea9
generated_at: '2026-12-13T12:35:02+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f142ed7c518c391e35eb
source_anchor: We've been using skills in Claude Code extensively at Anthropic with
  hundreds of them in active use
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:35:01+00:00'
  source_content_hash: f142ed7c518c391e35ebb410af857069381758615584ffd12558e801de81cea9
  reading_scope: full_text
---

# Claude Code 团队分享技能（Skills）构建与使用经验

博客介绍 Anthropic 内部在 Claude Code 中大规模使用数百个 skills 的经验。文章将内部 skills 归为九类（库用法、验证、数据查询、工作流自动化、脚手架、代码质量、部署运维、调试、例行维护），指出验证类 skills 对输出质量影响最大，并给出写作要点：突出 Gotchas、用文件夹结构做渐进披露、description 写触发条件、用脚本和 hooks 赋能模型、通过 config.json 存用户配置。

**阅读价值：**帮助开发者为 Claude Code 设计和组织 skills：提供九类分类框架用于找出技能库空白，附具体写作与共享实践（repo 内共享 vs 插件市场、用 PreToolUse hook 记录使用情况），可直接参考其内部示例如 signup-flow-driver、babysit-pr 等设计自己的技能。

**证据与限制：**内容基于 Anthropic 内部团队在当时的实践经验，属经验总结而非对照实验结论；九类分类是作者自述的参考框架而非确定性标准；skills 最佳实践仍在演进，部分配置选项和文档链接可能随版本变化。

[原文](https://claude.dev/blog/lessons-from-building-claude-code-how-we-use-skills)
