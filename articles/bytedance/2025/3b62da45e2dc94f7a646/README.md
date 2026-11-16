# Seed-OSS-36B 开源模型发布

[字节豆包 博客索引](../../../../indexes/zh/bytedance/README.md) · [按年份浏览](../../../../indexes/zh/bytedance/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-08-21

博客介绍字节跳动 Seed 团队以 Apache-2.0 许可开源 Seed-OSS-36B 模型，使用 12T tokens 训练。模型原生支持最长 512K 上下文，提供可动态调节的思考预算以控制推理长度，并针对推理与工具使用、问题解决等 agent 任务做了优化。官方还同时发布含与不含合成指令数据的两个 Base 版本，以及后训练得到的 Instruct 版本，官方评测称其在同规模开源模型中数学、代码、推理与长文本处理接近或达到最好水平。

### 用途

开发者可了解该开源 36B 模型的上下文长度、思考预算控制等特性，用于选型对比、本地部署实验或后训练研究；两个 Base 版本为研究合成指令数据对预训练影响提供了对照材料。

### 证据与限制

评测结果为官方自报的基准测试成绩，未包含第三方独立验证；发布时间标注为 2025-08-21，后续迭代情况以官方更新为准。

[原文](https://seed.bytedance.com/en/blog/seed-oss-open-source-models-release)
