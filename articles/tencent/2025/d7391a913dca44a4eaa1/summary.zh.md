---
article_id: d7391a913dca44a4eaa1
source_content_hash: 80bd74c165b77b20d49ee0b8c1055d85959de08064cf6827af5bd97a36f71e81
generated_at: '2026-12-11T03:18:52+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 80bd74c165b77b20d49e
source_anchor: comprising 80 billion total parameters, yet activating only 13 billion
  parameters per input
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:18:52+00:00'
  source_content_hash: 80bd74c165b77b20d49ee0b8c1055d85959de08064cf6827af5bd97a36f71e81
  reading_scope: full_text
---

# Hunyuan-A13B 技术报告：80B 总参、13B 激活的 MoE 开源模型

腾讯混元团队发布的 Hunyuan-A13B 技术报告介绍了一款细粒度 MoE 开源大语言模型，总参数 80B、推理时仅激活 13B，采用 1 个共享专家加 64 个非共享专家、每次激活 8 个专家的结构，并结合 GQA 与 SwiGLU。预训练在约 20T token 语料上进行（含 250B 高质量 STEM token），经退火阶段和长上下文阶段将窗口扩展到 256K；后训练采用“推理 SFT→推理 RL→通用 SFT→通用 RL”四阶段流程，RL 使用 GRPO，配合结果奖励模型和支持 36 种编程语言的沙箱反馈，并加入双模式思维链（fast-thinking/slow-thinking，通过 /think 与 /no think 标签切换）。评测显示基础模型在 14 个基准中 12 个优于 Hunyuan-Large（激活参数约为其 1/4）；后训练模型在 AIME2024 得 87.3、BBH 89.1、ZebraLogic 84.7，在 BFCL v3（78.3）、τ-Bench（54.7）、ComplexFuncBench（61.2）、C3-Bench（63.5）等 agent 基准上领先；RULER QA 子任务平均 76.7，64K-128K 区间保持 73.9。报告还给出吞吐数据：batch 32、输入 2048、输出 14336 时约 1982 tokens/s。

**阅读价值：**了解 MoE 架构设计选择（共享专家数量实验）、四阶段后训练与双模式 CoT 的具体实现，以及将 13B 激活参数模型与更大模型对比的基准结果，可作为低资源部署和 agent 场景选型的参考。

**证据与限制：**所有结果来自报告自报的基准评测，对比对象和内部基准（如 ArtifactsBench、LengthCtrl、ComplexNLU）由官方设计，可能存在数据污染与选择偏差；吞吐数据为特定 batch 与长度设置下的测量值，实际部署表现因框架和硬件而异；报告未提供第三方独立复现结果。

[原文](https://raw.githubusercontent.com/Tencent-Hunyuan/Hunyuan-A13B/main/report/Hunyuan_A13B_Technical_Report.pdf)
