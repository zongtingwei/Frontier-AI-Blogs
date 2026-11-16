# Qwen2.5-Omni：端到端多模态模型发布

[阿里 Qwen 博客索引](../../../../indexes/zh/qwen/README.md) · [按年份浏览](../../../../indexes/zh/qwen/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-03-27

博客介绍 Qwen2.5-Omni-7B，采用 Thinker-Talker 架构端到端处理文本、图像、音频和视频输入，并以流式方式生成文本与自然语音。博客提出 TMRoPE 时间对齐多模态位置编码，用于同步视频与音频时间戳。官方评测称其在 OmniBench 等多模态任务上达到当时先进水平，音频能力超过同规模的 Qwen2-Audio，与 Qwen2.5-VL-7B 表现相当。

### 用途

可用于了解该端到端多模态模型的架构设计（Thinker-Talker、TMRoPE）与评测结果；模型权重当时在 Hugging Face、ModelScope 等平台开放下载，并附技术文档和 Demo。

### 证据与限制

评测结果为官方自报的基准对比，未提供第三方验证；文章未给出具体分数数字，需查阅论文核实；后续改进计划仅为官方预期。

[原文](https://qwenlm.github.io/blog/qwen2.5-omni)
