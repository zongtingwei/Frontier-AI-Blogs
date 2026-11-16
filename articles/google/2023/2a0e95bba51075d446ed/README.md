# Open X-Embodiment推动跨机器人学习

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2023.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2023-10-03

Google DeepMind与33个学术实验室汇集22种机器人的数据，建立Open X-Embodiment数据集，覆盖500多项技能、15万项任务和逾100万个回合，并训练RT-1-X与RT-2-X。官方报告，RT-1-X在五个实验室、五种常用机器人上的平均成功率较各自专用方法提高50%；RT-2-X在新技能测试中的成功率是RT-2的三倍，并表现出更好的空间关系理解。

### 用途

当时发布的数据集和RT-1-X模型检查点可用于跨本体训练、迁移评测和复现基线，减少单个实验室收集多机器人演示数据的负担。

### 证据与限制

结果来自合作方特定任务和官方评测，50%是平均相对提升，不代表所有环境；跨平台共同训练带来新能力依赖足够高容量架构，博客未证明模型可安全通用部署。

[原文](https://deepmind.google/blog/scaling-up-learning-across-many-different-robot-types)
