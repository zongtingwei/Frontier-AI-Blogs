---
article_id: c95c66e90efeaf3c7cb1
source_content_hash: 260188fd0bd8cb4674add40d0d256c31cfd1616499bf0647fca2065c5ff609f1
generated_at: '2026-11-16T08:43:03+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 260188fd0bd8cb4674ad
source_anchor: a native language world model that simulates agent environments across
  seven domains
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:43:02+00:00'
  source_content_hash: 260188fd0bd8cb4674add40d0d256c31cfd1616499bf0647fca2065c5ff609f1
  reading_scope: full_text
---

# Qwen-AgentWorld：面向通用智能体的语言世界模型

博客介绍Qwen-AgentWorld，一个以环境建模为训练目标（CPT→SFT→RL）的语言世界模型，单一模型覆盖MCP、Search、Terminal、SWE、Web、OS、Android七类智能体交互环境，GUI域以可渲染代码而非像素作为观测。官方报告Qwen-AgentWorld-397B-A17B在配套基准AgentWorldBench上取得58.71的最高均分，超过GPT-5.4（58.25）。博客还报告两种应用范式：作为解耦模拟器进行可控Sim RL（MCPMark +12.3、WideSearch +16.3，WideSearch上F1 50.3%对比Real RL 45.6%）；作为统一智能体基础模型，单轮无工具的LWM RL热身可跨七个基准迁移，其中三个为完全域外（Claw-Eval +11.3、QwenClawBench +9.7、BFCL v4 +9.0）。

**阅读价值：**可用于了解语言世界模型的训练配方（turn级信息论损失掩码、拒绝采样思维轨迹、GSPO混合奖励）、AgentWorldBench评测流程，以及开源的Qwen-AgentWorld-35B-A3B（256K上下文，支持SGLang/vLLM部署）在智能体RL环境模拟和智能体基础模型预训练中的用法。

**证据与限制：**性能数字为官方自报的LLM评审评分，依赖评审模型质量；Sim RL与LWM迁移效果主要在博客所列基准和特定模型规模上验证，属初步验证而非普适结论；397B-A17B模型未在博文中说明开源；Sim RL效果依赖足够详细的初始状态。

[原文](https://qwen.ai/blog?id=qwen-agentworld)
