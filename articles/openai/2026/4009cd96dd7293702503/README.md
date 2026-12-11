# GPT‑6.2 Astra 用 AI 重建冷冻电镜分子结构：CryoAnalysisBench 基准介绍

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-10

博客介绍 OpenAI 与 Ligo Biosciences 联合构建的 CryoAnalysisBench，共 100 个任务，覆盖密度图重建、原子模型构建、局部分辨率提升及从原始电影到模型的全流程。GPT‑6.2 Astra 在不使用 RELION、Coot 等专业软件时自行编写 GPU 加速代码，在部分数据集上数小时内完成分析：apoferritin 达 1.50 Å、β-半乳糖苷酶 1.76 Å、20S 蛋白酶体 2.03 Å，超过 80% 复合物的骨架 Cα lDDT 达到至少 0.85。

### 用途

了解该基准的任务构成、评分方式及 AI 智能体在冷冻电镜分析中的具体表现数据，可用于评估此类智能体在结构生物学流程中的参考能力，以及判断哪些复杂度较高的样品仍需专家处理。

### 证据与限制

结果为模型厂商自报的基准评测，智能体主要在较简单复合物上达到专家级表现；部分失败案例中早期决策错误会影响后续分析，性能可靠性仍待提升。博客结论属参考价值，不代表实际科研环境下的通用替代。

[原文](https://openai.com/index/reconstructing-molecular-structures-with-ai)
