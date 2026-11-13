# OpenAI API 模型蒸馏：整合数据存储、评测与微调

[OpenAI 文章索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-10-01

文章介绍当时推出的模型蒸馏工作流，将 Stored Completions、测试版 Evals 与微调整合，让开发者用 GPT‑4o、o1‑preview 等模型的输出训练成本较低的模型。示例先建立 GPT‑4o mini 的任务评测，再收集和筛选 GPT‑4o 输入输出对，完成微调后重新评测。若性能未达要求，则继续改进数据、训练参数或补充薄弱场景样本，以判断是否适合生产部署。

### 用途

提供从基线评测、生产样本整理到迭代微调的完整流程，便于设计针对特定任务的成本与性能优化实验。

### 证据与限制

文中未给出具体任务的性能或成本实测，蒸馏不保证小模型全面达到大模型水平；产品开放范围、测试状态及免费额度均为当时安排。

[原文](https://openai.com/index/api-model-distillation)
