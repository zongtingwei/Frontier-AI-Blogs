# 推理模型难以控制思维链，这对AI安全是好事

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-03-05

OpenAI介绍开源评测套件CoT-Control，用GPQA、MMLU-Pro、HLE、BFCL、SWE-Bench Verified等基准生成超13,000个任务，每个任务给模型一条关于思维链本身的指令（如只用小写字母、避免特定关键词），测量其遵守比例。测试13个推理模型发现前沿模型CoT可控性很低，介于0.1%至15.4%；可控性随模型规模略升，但随更长推理时间和更多后训练下降（OLMo-3-7B-RL-Zero-Math的RL训练使分数降逾十倍）。作者认为这表明当前模型难以主动混淆推理逃避监控，思维链监控仍是可靠的安全保障层。

### 用途

可用CoT-Control开源评测度量推理模型的思维链可控性，作为模型能力提升时的早期预警指标；官方将从GPT-5.4 Thinking开始在系统卡中报告该指标与CoT可监控性。

### 证据与限制

评测用遵循CoT指令作为代理指标，未直接测试自然追求未对齐目标的模型是否能逃避监控；仅覆盖有限的可控性类型，可能高估或低估。低可控性本身不足以保证高可监控性，其他机制（如对CoT的直接优化压力）仍可能使监控退化。结果反映测试时点的模型状态，需持续评估。

[原文](https://openai.com/index/reasoning-models-chain-of-thought-controllability)
