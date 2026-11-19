# 腾讯发布并开源 Hy3 preview：混合专家模型强化智能体能力

[腾讯混元 博客索引](../../../../indexes/zh/tencent/README.md) · [按年份浏览](../../../../indexes/zh/tencent/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-04-24

腾讯发布并开源 Hy3 preview，总参数2950亿、激活参数210亿的MoE模型，支持256K上下文，融合快慢思考能力。博客称其在复杂推理、指令遵循、编码与智能体任务上有显著提升，推理效率提高40%；已在腾讯元宝、CodeBuddy 等产品中集成，在 CodeBuddy 与 WorkBuddy 中首Token时间降低54%、端到端响应时间降低47%，并声称可稳定支持最多495步的智能体工作流。模型已上架 GitHub、Hugging Face 等平台，支持 vLLM 和 SGLang。

### 用途

了解 Hy3 preview 的架构规格、基准表现、定价（输入约0.18美元/百万tokens）与部署途径，可用于评估是否用于智能体开发、编码与文档处理等场景。

### 证据与限制

数据来自腾讯官方发布，基准成绩与企业自报效率指标未经独立验证；'最智能''最优智能密度'等为官方表述，真实用户环境表现以腾讯内部产品为背景，部分功能为预览版，正式发布前可能调整。

[原文](https://www.tencent.com/tencent-unveils-hy3-preview-model-enhances-agent-capabilities-and-real-world-usability)
