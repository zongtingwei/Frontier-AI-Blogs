---
article_id: f00e832cfc9d97418dc9
source_content_hash: 5e687cd4bc9a38ad7ba1d5876143e964058092eaea1e27fe170d0a6c6f7d7985
generated_at: '2026-12-09T00:48:45+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 5e687cd4bc9a38ad7ba1
source_anchor: We planted eight anti-patterns in our support-desk benchmark one at
  a time
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-09T00:48:45+00:00'
  source_content_hash: 5e687cd4bc9a38ad7ba1d5876143e964058092eaea1e27fe170d0a6c6f7d7985
  reading_scope: full_text
---

# Unhobbling agent harnesses：解除 agent harness 反模式限制指南

博客介绍 agent harness 工程需在添加结构与不过度约束模型之间平衡，并列举七类反模式：验证仪式指令、逐次中间审查、要求写出推理、固定流程规则、过窄工具、强制子代理委派，以及隐藏或扭曲时间/token 等资源信号。文中以玩具客服支持台基准测试给出量化影响：如审查每个工具调用使每工单成本约升89%且不提升准确率，强制专门代理查证使成本约升55%，6,000 token 预算使每班最后五张工单仅解决41%（40,000 token 预算为100%）。同时提供 harness-audit 和 prompt-audit 命令（位于 claude-api skill），自设八项反模式的审计平均降低每工单成本约23%。

**阅读价值：**可据此审查并清理针对新模型已失效的 harness 结构：用 effort 参数控制工作量、提供通用工具（shell/SQL）、展示真实时间与 token 限制、避免 IMPORTANT/MUST 等强调词和强制子代理角色，并运行 prompt-audit 与 harness-audit 检查提示词和 harness 代码，建议改动前后跑 evals 对比分数与成本。

**证据与限制：**成本与解决率数字来自官方自建的玩具支持台基准测试，属企业自报结果；审计实验中的反模式是官方自行植入的，作者注明仅作示例。指导基于特定 Claude 版本（如 Opus 5.5、Fable 5.2）的行为，未必适用于其他模型或所有 harness，官方建议以自身 evals 验证效果。

[原文](https://claude.dev/blog/unhobbling-agent-harnesses)
