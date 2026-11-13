---
article_id: e94fc2f0f03f56919cc9
source_content_hash: 930a79cdfeb4f202d41afca0605931a359ccd9030be7fec813dfbd1323bd2120
generated_at: '2026-11-13T06:33:39+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: fafc6f2b09b62a
source_anchor: The finished proof was checked by Lean; it uses just Lean’s three standard
  axioms
validation: schema, Chinese text, exact source anchor, source version
---

# 费马大定理的形式化验证

官方报告，Claude 在少量人类高层指导下，用11天完成费马大定理的端到端 Lean 形式化证明，生成约1300万行代码，最终证明使用29,500个中间定理。团队借助 Prove2Me 的定理依赖图、编译优化和检索复用机制组织多智能体协作，成品通过 Lean 检查并核对了定理陈述。工作沿用已有证明路线，主要贡献在于机器可检验的形式化，而非提出新的数学证明思路。

**阅读价值：**为大规模数学形式化提供工程参考，尤其是依赖图调度、并行证明和定理复用；也展示了用形式化检查辅助评审 AI 数学成果的路径。

**证据与限制：**成果依赖 Mathlib、专用协作平台和内部研究模型，耗用约60亿输出令牌；形式检查基于 Lean 标准公理，不能替代人类可理解的阐释，也不代表普通配置具有同等能力。

[原文](https://www.anthropic.com/research/formalizing-fermats-last-theorem)
