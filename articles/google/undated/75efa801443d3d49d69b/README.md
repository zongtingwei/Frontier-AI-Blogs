# Gemini 2.5 Deep Think 模型卡：并行思考推理模型的能力、评测与前沿安全评估

[Google 报告目录](../../../../indexes/zh/google/reports.md) · [原始 PDF](files/4f38096e3dffa489aeb429f85a17e07e0870ad1e8ebd480cb55bf0819515c267.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：Updated 1 August 2025

该报告（2025年8月1日发布）介绍 Gemini 2.5 Deep Think，这是 Gemini 2.5 家族中的增强推理模型，使用并行思考同时测试多个假设，并通过强化学习在多步推理、问题求解与定理证明数据及高质量数学解答语料上训练。模型为稀疏 MoE 架构，支持文本、图像、音频、视频输入（1M token 上下文），输出 192K token。评测显示：Humanity's Last Exam（无工具）34.8%，IMO 2025 达铜牌级别（pass@1 60.7%），AIME 2025 99.2%，LiveCodeBench v6 87.6%，均优于 Gemini 2.5 Pro。前沿安全框架评估中，CBRN Uplift Level 1 达到早期预警阈值但未确认达到 CCL，官方采取预防性缓解措施；Cyber Uplift Level 1 持续达到早期预警阈值；机器学习 R&D 与欺骗性对齐相关 CCL 均未达到。已知限制包括幻觉、偶发响应慢或超时，知识截止日期为2025年1月，且有时过度拒绝良性请求。

### 用途

可了解该推理模型在数学竞赛、编程与推理基准上的具体成绩及其与 Gemini 2.5 Pro、OpenAI o3、Grok 4 的对比口径（无工具、采样方式），以及官方按 Frontier Safety Framework 对 CBRN、网络安全、ML R&D 和欺骗性对齐四个风险域的完整评测方法、结果与部署缓解措施，适合用于模型能力与安全评估的参照。

### 证据与限制

所有能力数据为 Google 自报的基准分数，不同基准采样口径不一（IMO 2025 为 pass@1，其余来自 matharena.ai 为 best of 32），且与旧版模型卡结果不直接可比；评测使用与线上部署略有差异的 Deep Think 算法实现；CBRN 是否达到 CCL 仍未定论，外部安全测试为中期结果，不构成对真实攻击可行性的证明。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2-5-Deep-Think-Model-Card.pdf)
