# SIMA 2 技术报告：基于 Gemini 的通用 3D 虚拟世界具身智能体

[Google 报告目录](../../../../indexes/zh/google/reports.md) · [原始 PDF](files/f4da71f6a7c84852dec61b798c6c837ba6a9e0b56ce9b6fd3b3cbc86f33adda4.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：2025-12-05

报告介绍 SIMA 2，一个基于 Gemini Flash-Lite 微调的通用具身智能体（VLA），在多种 3D 研究环境和商业游戏（如 Valheim、No Man's Sky、Space Engineers 等）中以 720p 视频帧为输入、通过模拟键鼠接口输出结构化文本动作，同时支持对话、内部推理、多模态（草图/图表）指令和零样本多语言指令。训练使用混合的人类示范数据（含 Setter-Solver 双人标注）、Gemini 合成的 bridge 数据以及基于可验证奖励的在线强化学习。结果显示 SIMA 2 在训练环境的人评和自动评测中成功率约为 SIMA 1 的两倍，接近受限人类基线；在完全未见环境 ASKA 和 MineDojo 上比 SIMA 1 高逾 10%，MineDojo 50 类任务完成 26 类；未微调的基线 Gemini Flash-Lite/Pro 仅 3.2%/7.0% 成功率，而 SIMA 2 在 LiveCodeBench、AIME、GPQA Diamond 上仅相对下降约 4-25.5%。报告还展示与 Gemini Pro 分层组合完成复杂图表任务，以及在 ASKA 和 Genie 3 环境中用 Gemini 任务生成器与奖励模型实现基于自生成经验的自我改进，Agent 逐步逼近乃至部分超过人类参考轨迹得分。

### 用途

可用于了解如何将基础模型微调为具身智能体而不显著损失推理能力（混合预训练数据、bridge 数据、RL 设计）；其自我改进流程（Gemini 任务生成器 + 评分奖励模型）和评测套件 2.0 设计（持久性检测、序列任务、人类基线）可为具身智能体研究与评测提供参考。

### 证据与限制

所有结果来自 Google DeepMind 自报的虚拟环境和游戏评测，未涉及真实物理世界；自我改进仅在 ASKA、Genie 3 等特定环境初步验证；人机对比 cautioned 差异（人类多因超时失败、智能体多因探索不佳），不可直接等同；SIMA 2 在长程多步推理、记忆上下文和精细动作方面仍有限制；Gemini Pro 组合示例属定性演示；报告以有限研究预览形式发布。

[原文](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/sima-2-an-agent-that-plays-reasons-and-learns-with-you-in-virtual-3d-worlds/SIMA_Tech_Report_2025.pdf)
