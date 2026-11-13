---
article_id: 9de9666d511a8697c912
source_content_hash: b819957b4016244419b6d49e114ed796c79b73363da391bfea16b23b3eb821e8
generated_at: '2026-11-13T07:07:31+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 91aca95b5656c4
source_anchor: under the constraints of the take-home test, we no longer had a way
  to distinguish
validation: schema, Chinese text, exact source anchor, source version
---

# 如何设计在 AI 辅助下仍有区分度的技术测评

文章回顾 Anthropic 性能工程招聘作业的三次迭代：最初让候选人优化模拟加速器上的程序，但随着 Claude 能力提升，限时成绩已难区分最强候选人与模型。作者尝试更复杂的优化题后，转向使用高度受限指令集的新颖谜题，并将调试工具投入判断纳入考察。文章同时开放原题，强调在不限时条件下，最佳人类解法仍优于文中模型结果。

**阅读价值：**为允许 AI 辅助的技术招聘提供题目校准思路，提醒设计者同时检查模型基线、时间预算、工具使用判断与真实岗位代表性。

**证据与限制：**证据来自单一团队的招聘与内部模型测试；部分结果受人工提示、思考预算和运行框架影响，新题有效性仅有早期迹象，并牺牲了一部分工作真实性。

[原文](https://www.anthropic.com/research/AI-resistant-technical-evaluations)
