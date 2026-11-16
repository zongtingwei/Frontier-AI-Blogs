# Veo 3.1 Lite 模型卡：视频生成系统技术报告

[Google 报告目录](../../../../indexes/zh/google/reports.md) · [原始 PDF](files/f30b285064f2a5f1fd7c4e6cb063d87e6a265c35f5b05712dd3df6eb739866f3.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：Updated 8 April 2026

报告介绍 Veo 3.1 Lite，是 Veo 3 系列新增的视频生成系统，可依据文本提示或输入图像合成带音频的高分辨率视频。该模型基于 Veo 3，其架构、训练数据、数据处理、硬件与软件信息均沿用 Veo 3 模型卡，本卡未单独展开。模型通过 Gemini API、Gemini AI Studio、Google Cloud / Vertex AI、Google Flow 和 Google Workspace 渠道以 API 形式分发。评测方面，报告将 Veo 3.1 Lite 与 Veo 3.1 Fast 在文生视频（T2V）和图生视频（I2V）两种任务上对比：T2V 在 1000 条提示上取得 54.6% 的总体胜率，I2V 在 646 条提示上取得 47.2% 的总体胜率。安全方面，报告称基于安全评测未发现 Veo 3.1 Lite 相比 Veo 3.1 出现安全回退。模型的预期用途、已知局限与可接受使用政策均指向 Veo 3 模型卡。

### 用途

开发者可通过本报告快速了解 Veo 3.1 Lite 的输入输出形态、分发渠道及其与 Veo 3.1 Fast 的胜率对比结果，用于判断是否采用该 API 生成带音频的高分辨率视频；详细架构、数据和局限需查阅 Veo 3 模型卡。

### 证据与限制

报告架构、训练数据、已知局限等内容均转引 Veo 3 模型卡，本卡未提供独立细节；评测仅给出与 Veo 3.1 Fast 对比的胜率，未说明评测方法、人员或维度细节，也非绝对性能指标；安全结论为开发者自报的安全评测结果。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Veo-3-1-Lite-Model-Card.pdf)
