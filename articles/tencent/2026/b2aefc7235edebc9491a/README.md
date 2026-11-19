# 腾讯发布 Hy4 flash：面向日常任务的高性价比模型

[腾讯混元 博客索引](../../../../indexes/zh/tencent/README.md) · [按年份浏览](../../../../indexes/zh/tencent/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-16

博客介绍 Hy4 flash，总参数 224B（含 64B Engram）、每 token 激活 12B，原生多模态，支持 1M token 上下文，API 定价低于 Hy4。官方通过混合注意力、LatentMoE、自蒸馏、强化学习及 4-bit 量化等优化成本，自建 WorkIndex 基准显示其单任务成本为 Hy4 preview 的 1/13，性能略高于 Hy4 preview。模型已在腾讯云 TokenHub、WorkBuddy、元宝等多平台上线，并在 GitHub、Hugging Face 等开放权重。

### 用途

了解 Hy4 flash 的架构参数、定价与官方报告的内部评测数据（WorkBuddy、微信支付、企业微信、王者荣耀、ima、QQ、Marvis 等场景的效率与质量对比），可用于评估日常办公类任务的模型选型；开放权重便于下载部署。

### 证据与限制

主要性能与成本数据来自腾讯自建的 WorkIndex 基准及内部盲测（85 名内部用户、259 个任务），各业务线收益为官方自报结果，非独立第三方验证；复杂长程编码任务官方仍推荐使用 Hy4。

[原文](https://hunyuan.tencent.com/hy4-flash)
