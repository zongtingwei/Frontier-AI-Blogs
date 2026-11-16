# 用模仿学习创建交互智能体MIA

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2021.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2021-12-08

博客介绍DeepMind的多模态交互智能体（MIA），在3D虚拟环境Playhouse中融合视觉感知、语言理解与生成、导航和操作，与人类进行物理和语言交互。训练采用行为克隆加自监督学习，并通过语言游戏收集了合计2.94年的实时人类交互数据；在人类评分的在线交互中MIA成功率达70%以上，约为人类自身成绩的75%。学习新对象只需不到12小时、新动词'to clear'只需1小时演示即达上限性能，且随数据与模型规模增大性能明显提升。

### 用途

了解多模态交互智能体的数据收集、层级控制训练策略和小样本快速适应结果，可作交互式智能体训练与评估的参考。

### 证据与限制

结果基于Playhouse模拟环境和当时的人工评估；博客指出开放式行为带来量化评估困难，基于人类反馈的进一步学习留待未来工作。

[原文](https://deepmind.google/blog/creating-interactive-agents-with-imitation-learning)
