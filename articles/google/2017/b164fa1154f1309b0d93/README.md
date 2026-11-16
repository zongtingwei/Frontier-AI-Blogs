# 用神经网络进行关系推理与物理预测

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2017.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2017-06-06

博客介绍两篇论文：可插入现有架构的Relation Network通过配对对象表示并学习关系进行推理，Visual Interaction Network则从少量视频帧推断对象状态并预测物理演化。前者在CLEVR取得95.5%，高于标准架构的68.5%和人类的92.5%，并在20项bAbI任务中的18项超过95%；后者在台球、弹簧和引力行星系统等实验中可准确预测数百步，优于已发表模型及去除关系推理的变体。

### 用途

为视觉问答、文本推理和基于视频的对象动态预测提供模块化网络设计、对照实验和基准结果。

### 证据与限制

结果限于所列基准和受控物理系统，“超人类”仅指CLEVR指标；博客关于可扩展性和广泛泛化的判断尚未由这些实验充分证明。

[原文](https://deepmind.google/blog/a-neural-approach-to-relational-reasoning)
