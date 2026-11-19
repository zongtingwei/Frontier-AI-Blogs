# Genie 4 模型卡：实时交互式世界生成系统技术报告

[Google 报告目录](../../../../indexes/zh/google/reports.md) · [原始 PDF](files/d774538803d32931647bdeee3b70ddf755e649ad5df24864d4c0fb722d94dbbc.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：Updated 18 November 2026

报告介绍 Genie 4，一个基于 transformer 的多模态世界生成系统，构建于 Gemini Omni Flash 之上，并使用 Gemini 负责推理与实时引导。输入为文本、图像和实时用户操作（如键盘鼠标），输出为最高 24 帧/秒的 720p 实时视频及同步音频，包括音乐、环境音和可实时调整的交互对话。训练数据涵盖视频、音频、图像和文本，经过去重、安全过滤和质量过滤处理。评测采用人工与自动化基准，与 Genie 3 等早期世界模型对比，报告称 Genie 4 在照片级真实感、流畅运动和实时引导方面显著改进。计划通过 Project Genie 分发。

### 用途

了解该系统的输入输出规格、架构依赖、评测维度、已知局限和内容安全缓解措施，可用于评估实时交互式世界模拟在机器人训练环境、智能体研究或交互体验开发中的应用边界。

### 证据与限制

报告称模型属于早期演进研究领域的预览版本：长会话中视觉细节和物体恒存性会漂移，复杂物理交互、实时音频准确性、文字渲染、空间精度和长期一致性仍是研究中的问题。结果为开发者自报对比，未提供具体数值。前沿安全评估基于对 Gemini 3.1 Pro 和 Gemini 3.7 Flash 的结论间接推断，而非对 Genie 4 的直接评测。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Genie-4-Model-Card.pdf)
