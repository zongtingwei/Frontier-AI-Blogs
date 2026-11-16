---
article_id: e94fc2f0f03f56919cc9
source_content_hash: acd17776502cea47625b6e3db7b1ab3b253a6e9ffed11f483cd11add1042ae43
generated_at: '2026-11-16T06:30:42+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: acd17776502cea47625b
source_anchor: In 11 days, working largely autonomously, Claude produced the first
  end-to-end, computer-checked proof of FLT
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T06:30:42+00:00'
  source_content_hash: acd17776502cea47625b6e3db7b1ab3b253a6e9ffed11f483cd11add1042ae43
  reading_scope: full_text
---

# 用 Lean 形式化费马大定理：Claude 多智能体 11 天完成首个机器验证证明

博客宣布 Claude 多智能体系统在 11 天内基本自主完成费马大定理的首个端到端机器验证证明，写下 1300 万行 Lean 代码、证明 30300 个定理（最终使用 29500 个）。证明遵循 Darmon、Diamond 和 Taylor 对 Wiles 证明的简化版本，人类输入仅限于 Tianyi Peng 的少量高层指示；早期尝试失败后，改用 Prove2Me 协作平台维护定理 DAG、加速 Lean 编译并支持检索复用，约消耗 60 亿输出 token（来自能力大致相当于 Claude Fable 5.1 的通用内部研究模型）。Kevin Buzzard 审阅了证明，确认除数学公理外无额外假设。

**阅读价值：**了解 AI 自动形式化复杂数学证明的具体工程方法（多智能体协作、DAG 任务管理、编译优化），以及形式化验证对审阅数学成果和检验 AI 生成数学的潜在作用；完整证明和走读已在 GitHub 公开。

**证据与限制：**证明正确性由 Lean 自动检查，但原文未交代正式同行评审状态；所用为内部研究模型，结果能否在其他模型上复现未知；形式化不替代人类可读的数学阐述。

[原文](https://www.anthropic.com/research/formalizing-fermats-last-theorem)
