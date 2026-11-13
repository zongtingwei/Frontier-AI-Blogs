---
article_id: f8df3e0d3cc81402169f
source_content_hash: e9c90a75f69bda3ab0bc32f3bc087ec0d2bd4c44465c5e3d42bec1604d21ec72
generated_at: '2026-11-13T06:48:09+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 98632e34bd3d69
source_anchor: GPT‑Red is trained using self-play reinforcement learning, where the
  model and a collection of diverse defender LLMs
validation: schema, Chinese text, exact source anchor, source version
---

# GPT‑Red：通过自我改进提升模型安全鲁棒性

文章介绍内部自动化红队模型 GPT‑Red，通过与多种防御模型进行自博弈强化学习，生成提示注入攻击，并将攻击样本用于 GPT‑5.6 的对抗训练。官方报告，在复现的间接提示注入环境中，它成功攻击了84%的场景，人类红队为13%；GPT‑5.6 Sol 在其直接注入攻击下的失败率降至0.05%。文章还展示了自动售货代理和 Codex 数据外传测试，强调结合人工红队、分层防护与监控。

**阅读价值：**为构建自动攻击生成、对抗训练和留出场景评估流程提供参考，也提示应同时检查任务能力与过度拒绝，避免把减少正常操作误认为安全提升。

**证据与限制：**数据来自官方评估；人机比较、0.05%失败率及真实代理案例各有特定环境和统计口径，不能推导为所有部署中的通用安全保证。GPT‑Red 当时仅供内部使用。

[原文](https://openai.com/index/unlocking-self-improvement-gpt-red)
