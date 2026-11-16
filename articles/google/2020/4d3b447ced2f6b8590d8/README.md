# dm_control：连续控制软件与任务环境

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2020.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2020-06-15

博客介绍DeepMind的dm_control软件套件，包含自动生成的MuJoCo Python封装、与MuJoCo模型一一对应的PyMJCF对象层级（支持attach()方法组合模型）、Composer“游戏引擎”抽象（含Observable与Variation子模块）、Locomotion框架（Walker与Arena抽象），以及命名索引等特性。新增Control Suite域包括四足动物（含行走、奔跑、逃逸、取球任务）和精细的狗模型（含用嘴精确抓取取球任务），另含足球等运动任务和机械臂抓砖操作任务。

### 用途

为连续控制研究提供从建模到任务定义的完整工具链，PyMJCF的过程式建模和Composer的随机化工具便于生成多样化任务与域随机化实验。

### 证据与限制

博客为软件与任务的介绍性文档，未报告定量实验结果；环境任务的具体适用性需查阅相关代码与文档。

[原文](https://deepmind.google/blog/dm-control-software-and-tasks-for-continuous-control)
