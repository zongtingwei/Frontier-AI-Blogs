---
article_id: 287a6bf6715408113f4b
source_content_hash: 49909b0a6711a26508a5bbdebb1c6d05763321914f4fc6406ee1fa7a75ba0b94
generated_at: '2026-11-13T07:04:41+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: ef32a280df29c5
source_anchor: they all struggle to reliably control their CoTs
validation: schema, Chinese text, exact source anchor, source version
---

# 推理模型难以控制思维链：对安全监测的启示

OpenAI 提出开源 CoT-Control，用超过 13,000 个任务测试模型能否按要求改变思维链形式，例如避开关键词或只用小写字母。对 13 个推理模型的评测发现，所测前沿模型的控制成功率为 0.1% 至 15.4%；更长推理和更多后训练通常伴随控制能力下降。作者据此认为，主动改写思维链以规避监测在当时尚非主要风险，并建议持续追踪这一能力。

**阅读价值：**为思维链监测研究提供可复用的代理评测，可用于跟踪模型是否更擅长隐藏或调整推理表达。

**证据与限制：**遵循思维链格式指令只是规避监测能力的代理指标，未直接测试自然追求不当目标的模型；低可控性不能单独保证可监测性，也不保证未来模型保持这一特征。

[原文](https://openai.com/index/reasoning-models-chain-of-thought-controllability)
