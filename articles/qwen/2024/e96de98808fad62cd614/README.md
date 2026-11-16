# Qwen2.5-Math：支持中英文与工具辅助推理的数学模型

[阿里 Qwen 博客索引](../../../../indexes/zh/qwen/README.md) · [按年份浏览](../../../../indexes/zh/qwen/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-09-19

博客发布 Qwen2.5-Math 的1.5B、7B、72B基础模型、对应 Instruct 模型及72B数学奖励模型，支持中文和英文数学题，并结合 CoT 与 Tool-Integrated Reasoning。模型通过扩大数学语料、合成数据、拒绝采样和 GRPO 等流程训练；博客报告 Instruct 系列在 MATH、GSM8K、AIME、AMC 等基准上的成绩，并说明进行了去污染处理。

### 用途

可用于中英文数学题求解、代码辅助计算及研究 CoT、工具调用和奖励模型对数学推理的影响；Qwen-Agent demo 可在本地体验 TIR。

### 证据与限制

官方明确不建议将该系列用于其他任务；成绩依赖具体提示方式、解码设置、RM@k或TIR配置及所列基准。博客中的“领先”结论属于官方评测，不能直接推断为所有数学问题或实际教学场景中的准确率。

[原文](https://qwenlm.github.io/blog/qwen2.5-math)
