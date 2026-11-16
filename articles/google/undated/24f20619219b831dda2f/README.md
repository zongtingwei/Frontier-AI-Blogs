# Gemini 3.1 Flash-Lite Image 模型卡：图像生成与编辑能力报告

[Google 报告目录](../../../../indexes/zh/google/reports.md) · [原始 PDF](files/f03d4a695a24c480f5ace904589072919f65f4d23cca91c666811c1dcc984f80.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：Updated 30 June 2026

报告介绍 Gemini 3.1 Flash-Lite Image，一款基于 Gemini 3.1 Flash-Lite 的原生多模态模型，支持文本、图像、音频、视频输入（1M token 上下文窗口），输出图像（4K token）与文本（64K token），训练硬件为 Google TPU，软件为 JAX 和 ML Pathways。评测采用能力集与回归集两类：能力集涵盖 Text-to-Image（通用 T2I、多语言文本渲染、视觉设计）、编辑（通用编辑、风格化、角色/对象编辑、涂鸦编辑、多图与多轮对话等），方法包括 SxS 人工评测取 Elo 与胜率、单侧 AutoRater 评事实性与风格多样性。关键结果：通用 T2I 上 Thinking 版 Elo 为 1059.0±7.0，General Editing 为 983.0±9.0，低于同系列 Gemini 3.1 Flash Image（Nano Banana 2，通用编辑 1062.0±8.0）与 GPT 2 Response API（1122.0±12.0），高于 Gemini 2.5 Flash Image。已知局限包括小字号文本渲染模糊、角色一致性不完美、涂鸦编辑指令遵循不足、偶发空间方位混淆，知识截止日期为 2025 年 1 月。安全方面开展了红队测试与独立信任评估，前沿安全评估基于 Gemini 3.1 Pro 判断其不太可能达到 Critical Capability Levels。

### 用途

用于了解该模型在图像生成与编辑任务上的官方评测口径与 Elo 水平，可作为选型对比依据（与 Nano Banana 2、GPT 2 Response API、Flux 2 Pro 等同表对比）；已知局限清单可帮助用户在使用前规避小文本渲染、角色一致性等薄弱场景。

### 证据与限制

评测结果为 Google 自报的 SxS 人工评测 Elo 与 AutoRater 分数，反映特定评测集上的相对偏好，不代表真实应用效果；训练数据与架构细节均指向 Gemini 3.1 Flash-Lite 模型卡，本报告未单独披露；前沿安全结论由 Gemini 3.1 Pro 评估外推得到，非对该模型直接测试。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-1-Flash-Lite-Image-Model-Card.pdf)
