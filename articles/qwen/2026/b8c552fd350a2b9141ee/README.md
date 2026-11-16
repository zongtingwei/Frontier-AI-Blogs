# Qwen3-ASR 与 Qwen3-ForcedAligner 开源：语音识别与强制对齐模型发布

[阿里 Qwen 博客索引](../../../../indexes/zh/qwen/README.md) · [按年份浏览](../../../../indexes/zh/qwen/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-01-29

博客介绍 Qwen 团队开源三个语音模型：Qwen3-ASR-1.7B 与 0.6B 支持语言识别及 30 种语言、22 种中文方言的语音识别，基于 Qwen3-Omni 训练；Qwen3-ForcedAligner-0.6B 是非自回归时间戳预测模型，支持 11 种语言的文本-语音对齐。博客报告 1.7B 版本在开源和内部基准上达到开源 ASR 中的 SOTA，并与多家商业 API 对比；0.6B 版在并发 128 的在线异步模式下平均首 token 延迟低至 92 ms，可在 1 秒内转写 2000 秒语音。对齐模型的时间戳准确率实验显示其超过 Nemo-Forced-Aligner、WhisperX 和 Monotonic-Aligner 三个模型。

### 用途

可用于评估和选用开源语音识别与强制对齐模型：需要多语言、方言、歌曲带背景音乐转写或长音频（单条最长 20 分钟）场景可参考 1.7B 的基准对比结果；对延迟和吞吐敏感的部署场景可参考 0.6B 的效率数据；需要词级时间戳可用 ForcedAligner。三个模型权重及基于 vLLM 的推理-微调框架以 Apache 2.0 许可开源。

### 证据与限制

性能对比主要为官方自报的内部与公开基准结果，部分商业 API 对比基于其当时版本；0.6B 的吞吐数据（如并发 128 下转写 5 小时语音）依赖特定在线异步模式与部署条件，实际效果因硬件和场景而异；ForcedAligner 仅支持语音且单条最长 5 分钟。

[原文](https://qwen.ai/blog?id=qwen3asr)
