# Gemini 1.5 技术报告：Pro 与 Flash 多模态模型及百万级 token 长上下文评测

[Google 报告目录](../../../../indexes/zh/google/reports.md) · [原始 PDF](files/e9cabd1672ad0d32c2aa9c4e42d04dd55b519ea1945fbc2237bcbcb24b16add0.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：未标注

报告介绍 Gemini 1.5 家族两个模型：Gemini 1.5 Pro（稀疏 MoE Transformer）和 Gemini 1.5 Flash（更轻量、由 Pro 在线蒸馏、面向 TPU 高效推理）。在 needle-in-a-haystack 检索任务中，报告称 Gemini 1.5 Pro 在文本模态达到 10M token、音频约 107 小时（9.7M token）、视频 10.5 小时（9.9M token）时保持 >99% 召回；长文档 QA、长视频 QA 和长上下文 ASR 也有提升，如 15 分钟音频转写 WER 5.5%。核心能力方面，1.5 Pro 在 50 个基准中的 44 个优于 1.0 Pro，35/45 优于 1.0 Ultra；MMLU 85.9%、MATH 67.7%、HumanEval 84.1%。报告还展示了从约 500 页语法书内学习翻译 Kalamang 语（MTOB 上 1.5 Pro 英译 Kalamang 得 5.46/6，接近人类学习者的 5.60）、many-shot 上下文学习、规划（PDDL 和自然语言）以及 Flash-8B 小模型预览。

### 用途

可用于了解 2024 年时点 Gemini 1.5 Pro/Flash 的架构定位、长上下文评测方法（含多 needle、MRCR、1H-VideoQA、ASROB 等新基准设计与结果）、安全评估框架（政策违规、越狱、提示注入、记忆化、危险能力评测）以及各基准的具体分数，便于横向对比同类模型或复用其评测设计。

### 证据与限制

所有结果为 Google 自报，部分关键结果（如 10M token 检索、视频/音频 haystack）使用的是 2024 年 2 月版本的 1.5 Pro 而非最终版本；Kalamang 人工评分由一名非母语评分者完成，报告自认存在偏差；内存化、提示注入等安全评测基于特定攻击设置和模拟场景；生产力时间节省（如编程类 75%）为职业评分者估计值而非实测；报告未披露参数量、训练算力等细节，且数据为发布时点快照，不代表产品现状。

[原文](https://storage.googleapis.com/deepmind-media/gemini/gemini_v1_5_report.pdf)
