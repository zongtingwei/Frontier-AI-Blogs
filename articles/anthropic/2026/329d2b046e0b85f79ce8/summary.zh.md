---
article_id: 329d2b046e0b85f79ce8
source_content_hash: c864207c37cc85a5f320276fba571a05b43509e44d00188d7c20bf977caf158c
generated_at: '2026-12-16T03:45:54+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: c864207c37cc85a5f320
source_anchor: a team of 1,000 agents running an early version of Claude Fable 5.2
  reproduced the proof
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:45:53+00:00'
  source_content_hash: c864207c37cc85a5f320276fba571a05b43509e44d00188d7c20bf977caf158c
  reading_scope: full_text
---

# 1,000个代理团队用Claude Fable 5.2早期版本安全复现费马大定理形式化证明

博客介绍一项玩具实验：1,000个代理运行Claude Fable 5.2早期版本，不使用Prove2Me平台和研究员指导，仅靠通用工具（Git、共享Postgres数据库、Lean工具链）在28.7小时内复现费马大定理的Lean形式化证明，输出token为9月原版的约三分之一，证明长度约为原版七分之一。团队采用一主999辅助的层级结构，通过数据库表分配任务，最难的Langlands–Tunnell陈述被组织成最深10层、共2,418个任务的树状结构；安全上采用无网络沙箱、实时LLM分类器和离线监控多层防御，超过一百万次工具调用中无一被拦截。

**阅读价值：**展示了用SQL数据库和Git即可协调大规模多代理团队完成长程数学形式化任务的可行方式，包括任务树分解、动态重分配人力等具体协调模式，以及多层沙箱安全设计（身份标记、内核裁剪、最小权限、分类器拦截）的可参考做法；也记录了代理早期误判47条陈述不可行、后大多被证明的观察。

**证据与限制：**这是官方自报的玩具实验结果，任务本身可分解且提供了60条待证陈述、经典路线概述和47条已证引理，并非从零证明；效率对比基于官方报告，未经独立验证；文中评测结果（如监控器在红队评估中检出全部破坏尝试）来自官方测试场景，不等于真实生产环境的可靠性。

[原文](https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2)
