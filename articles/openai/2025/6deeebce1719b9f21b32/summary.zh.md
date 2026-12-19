---
article_id: 6deeebce1719b9f21b32
source_content_hash: 2b435c34e041e700683f1f407bc3cff6d694dd0171921707dc78db210fd90e80
generated_at: '2026-12-19T06:32:19+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 2b435c34e041e700683f
source_anchor: GPT‑5‑Codex uses 93.7% fewer tokens than GPT‑5. Conversely, for the
  top 10%
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:32:19+00:00'
  source_content_hash: 2b435c34e041e700683f1f407bc3cff6d694dd0171921707dc78db210fd90e80
  reading_scope: full_text
---

# OpenAI 发布 GPT‑5‑Codex 与 Codex 升级

博客介绍 GPT‑5‑Codex，即针对 Codex 中智能体编程优化的 GPT‑5 版本，训练覆盖从零构建项目、加功能与测试、调试、大规模重构和代码评审。模型按任务复杂度动态调整思考时间，测试中曾独立连续工作超过 7 小时；在 OpenAI 员工流量中，最简单 10% 用户请求比 GPT‑5 少用 93.7% token，最复杂 10% 则花两倍时间推理和迭代。同时更新 Codex CLI（图片输入、待办清单、三档审批模式）、IDE 扩展（VS Code、Cursor 等）、云环境（容器缓存使任务中位完成时间缩短 90%）与 GitHub 自动代码评审。

**阅读价值：**开发者可了解 GPT‑5‑Codex 的能力边界与推荐用法（仅用于 Codex 类智能体编程任务）、各端（CLI/IDE/云/GitHub）新功能的具体操作方式、按 ChatGPT 套餐划分的用量说明，以及沙箱默认禁网、可配置信任域名等安全设置。

**证据与限制：**评测数据多为 OpenAI 自报（员工流量 token 对比、内部代码评审人工评估），效率提升数字来自其官方报告；博客建议将 Codex 作为人工评审的补充而非替代。GPT‑5‑Codex 被官方定为生物与化学领域 High 能力并已实施防护措施；文中以当时发布情况描述，模型快照会定期更新。

[原文](https://openai.com/index/introducing-upgrades-to-codex)
