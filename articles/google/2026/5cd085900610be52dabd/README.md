# Gemini 推出智能体式视频理解功能

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-09-01

博客宣布在 Gemini 3.7 Flash、3.6 Flash 和 3.5 Flash-Lite 上推出智能体式视频理解：模型不再以固定帧率整体处理视频，而是通过内部工具动态搜索、扫描和检查目标片段。官方基准显示分析成本最高降低66%、token 消耗最高降低88%、准确率最高提升7%，长视频场景收益最明显。该功能已在 Google AI Studio 和 Gemini Enterprise Agent Platform 上线，使用标准 token 定价，无额外功能费。

### 用途

开发者可用 API 配置将 processing 设为 agentic，实现亚秒级片段检索、长视频检索、异常检测和计数等任务，显著降低长视频分析成本。

### 证据与限制

成本、token 与准确率数据来自 Google 在标准视频基准上的评测，属厂商自报结果；真实客户评价以图片形式呈现，内容细节无法从文本核验。

[原文](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-agentic-video-in-gemini)
