# 教AI构建科学模型：从Hodgkin-Huxley模型看建模三步骤

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-06

博客以Hodgkin-Huxley神经模型为引，将科学建模分为构建、约束、解释三步，并讨论AI在各环节的作用。约束环节可用仿真推断（SBI）返回参数分布而非单一拟合；构建环节可让LLM智能体生成多个候选模型并给出模型分布；解释环节最难交给AI，需要依赖模型分布判断哪些特征被数据约束、哪些仍有争议。

### 用途

帮助理解为何单一最优模型不足以提供科学洞见，以及SBI和LLM驱动建模智能体的适用场景与局限；对设计AI辅助科学建模流程有参考价值。

### 证据与限制

博客介绍的方法多为概念性综述与文献引用；文中承认现有系统大多只在重新发现已知模型上测试，尚缺乏对无已知答案问题的有效证据；解释环节的目标（'理解'）尚无公认度量。

[原文](https://www.anthropic.com/research/teaching-ai-to-build-scientific-models)
