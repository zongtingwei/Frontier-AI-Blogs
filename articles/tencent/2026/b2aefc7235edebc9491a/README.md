# 腾讯Hy4 flash面向日常办公的成本与性能优化

[腾讯混元 博客索引](../../../../indexes/zh/tencent/README.md) · [按年份浏览](../../../../indexes/zh/tencent/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-16

博客介绍Hy4 flash拥有224B总参数（含64B Engram）、每token激活12B，支持原生多模态和1M上下文；每百万token的缓存输入、输入、输出API价分别为0.003、0.070、0.281美元。其通过混合注意力、LatentMoE、Engram、自蒸馏、强化学习、megakernels、4位量化及DFly降本提速，官方称平均输出token减半、解码超过150 token/s。官方称总体任务表现略高于Hy4 preview，WorkIndex单任务成本为其1/13、Hy4的1/20及指定DeepSeek模型的1/8；85名内部用户对259项、27类任务盲测时，满意度接近Claude Haiku 5.5且端到端完成时间最短。

### 用途

官方推荐用于深度搜索、文档处理、幻灯片制作、简单前端演示和电脑操作等日常任务，复杂长程软件工程仍推荐Hy4；WorkIndex及公开智能体基准、合作方场景数据可用于核对质量、时延、token与任务成本的权衡。

### 证据与限制

WorkIndex是内部基准，效率及WorkBuddy、元宝、微信支付、企业微信等结果均为企业自报，盲测规模和场景有限，不能外推为普遍优势；DeepSeek成本对照采用Max档高峰价。当时免费及五折促销截至11月30日，OpenRouter上线和开放权重分别属于即将推出及未来计划。

[原文](https://hunyuan.tencent.com/hy4-flash)
