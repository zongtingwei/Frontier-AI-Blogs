# Gemma 4 开放模型：四种规模、多模态与本地部署

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-04-02

博客介绍采用 Apache 2.0 许可的 Gemma 4，包含 E2B、E4B、26B MoE 和 31B Dense；官方报告后两者当时在 Arena 开放模型文本榜分别排名第六、第三。全系列支持图像、视频、函数调用和结构化 JSON，端侧型号另支持音频输入，端侧与大型号上下文分别为 128K、最高 256K。26B 每次推理激活 38 亿参数，大型号未量化 bfloat16 权重可装入单张 80GB H100。

### 用途

可依据上下文长度、音频输入需求和显存条件比较端侧与工作站部署方案，并参考许可、权重入口和工具生态规划本地推理或任务微调。

### 证据与限制

榜单名次是当时快照，性能和近零延迟等表述来自官方；正文未呈现完整评测条件。BgGPT 与 Cell2Sentence-Scale 是既有定制案例，不能视为 Gemma 4 的验证结果，癌症治疗相关提及也未提供临床疗效证据。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4)
