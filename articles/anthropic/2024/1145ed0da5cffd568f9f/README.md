# Three sketches of ASL-4 safety case components：三个假设性安全论证草图

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-11-05

博客介绍Anthropic对尚未定义的ASL-4能力级别提出的三个假设性安全论证（safety case）草图：基于稀疏自编码器（SAE）特征的内部监测方案、接受模型可能恶意并依赖部署期监测与蜜罐的AI control方案、以及通过秘密scratchpad实验证明RLHF训练不会放大策略性欺骗的可信模型方案。文中假设模型已触发破坏行为（T1-T3）能力评估且无法排除相应风险，并逐项列出各草图的假设、验证方法与局限。作者明确表示这些不是官方政策或预测，且没有一个草图完全解决sabotage风险。

### 用途

可用于理解面向具备高策略性能力模型的安全论证结构思路，包括特征监测、AI control和训练激励分析三种范式，以及各自需要填补的研究缺口，为AI安全研究方向提供参考框架。

### 证据与限制

三个草图均为假设性示例，文中证据是基于乐观假设的设想结果，非实际实验或部署数据；ASL-4标准当时尚未由Anthropic正式定义；作者明确声明内容不构成承诺或计划，仅用于收集反馈和确定研究方向。

[原文](https://alignment.anthropic.com/2024/safety-cases)
