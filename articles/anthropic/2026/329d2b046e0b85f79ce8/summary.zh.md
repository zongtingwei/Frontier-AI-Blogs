---
article_id: 329d2b046e0b85f79ce8
source_content_hash: 38d872a4d5f15b7f51db05172d471532e27274ed95977d70d81a5b7f6f8fae4a
generated_at: '2026-11-16T06:29:34+00:00'
language: zh-CN
method: api_reading
generator: authorized logged-in Codex CLI
batch_id: 38d872a4d5f15b7f51db
source_anchor: The team took 28.7 hours, used one-third as many output tokens, and
  wrote a proof
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T06:29:34+00:00'
  source_content_hash: 38d872a4d5f15b7f51db05172d471532e27274ed95977d70d81a5b7f6f8fae4a
  reading_scope: full_text
---

# Claude Fable 5.2 千智能体团队的形式化证明与安全控制实验

官方报告称，1,000个运行早期 Claude Fable 5.2 的智能体在28.7小时内复现了费马大定理的形式化证明，输出 token 用量为此前实验的三分之一，证明长度为七分之一。团队通过 Git 和共享 Postgres 数据库分工、提交成果，并将最难的部分递归拆成2,418项任务，最终证明通过 Lean 检查。实验采用无网络沙箱、实时动作监控和离线审查，超过百万次工具调用中没有调用达到拦截阈值。

**阅读价值：**为大规模智能体协作提供具体设计参考：用数据库认领任务、共享进度，以递归任务树拆解难题，并结合独立沙箱、最小权限和监控限制执行范围。

**证据与限制：**这是官方报告的单项探索性实验，已提供60个待证命题、经典证明路线提示及此前形式化中的47个已证引理，不能视为从零发现数学证明或通用能力验证。本次运行仅使用实时动作监控，思维链监控在之后加入；未触发拦截不代表已证明安全，效率比较也不能单独归因于模型改进。

[原文](https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2)
