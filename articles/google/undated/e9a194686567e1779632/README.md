# Gemini 4 Carbon 模型卡：面向长程智能体工作流的模型信息与安全评估

[Google 报告目录](../../../../indexes/zh/google/reports.md) · [原始 PDF](files/256cec7935d0eee237a49e03a28697724c9053383e2a86a23e3c39d44ea02c67.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：Updated 10 November 2026

该报告是 Google DeepMind 于2026年11月发布的 Gemini 4 Carbon 模型卡。报告介绍该模型基于 Gemini 4 Argon，定位于复杂知识工作、工程、网络安全与科学推理等长程智能体任务，支持文本、图像、音频和视频输入，输入加输出上下文窗口合计最高1M token，输出为文本，并具有可配置的思考等级以平衡质量、延迟和成本。模型通过 Gemini App、Gemini API、Google AI Studio、Gemini for business、Google Antigravity、Google AI Mode 及面向经认证网络安全防御者的 Fairwind Program 等渠道分发。评测覆盖智能体编码、计算机使用、知识工作、科学与数学、多模态、长上下文和网络安全，结果截至2026年10月。内部自动化安全评测显示，相较 Gemini 4 Argon，文本安全提升3.50个百分点，多语言安全提升3.55个百分点，图像到文本安全下降1.00个百分点，语气和过度拒绝各变化0.10个百分点；报告指出这些结果采用改进后的评测方法，与此前模型卡不直接可比。人工红队由独立于模型开发团队的专家执行，儿童安全达到发布阈值，未发现严重问题。报告还说明通过预训练数据过滤、后训练对齐、系统级过滤与使用监控等措施降低风险，并强化了 CBRN 和网络安全滥用的 Frontier Safety 防护。

### 用途

可用于了解该模型当时的能力定位、分发渠道、上下文窗口规格、适用场景（如多步编码调试、科学研究、网络安全防御）以及已知局限与安全评测数据，为模型选型和使用条款参考提供依据。

### 证据与限制

模型架构、训练数据、硬件和软件细节均指向 Gemini 4 Argon 模型卡，本报告未给出具体基准分数表格内容；安全评测结果为自动化评估而非人工评估或红队评分，且与旧版模型卡不直接可比；知识截止为2026年3月，部分领域知识可能更旧；报告存在幻觉、越狱抵抗和超时等已知局限。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Carbon-Model-Card.pdf)
