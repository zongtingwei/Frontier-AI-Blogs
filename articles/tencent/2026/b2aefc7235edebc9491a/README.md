# 腾讯 Hy4 flash 发布：主打性价比的日常生产力多模态模型

[腾讯混元 博客索引](../../../../indexes/zh/tencent/README.md) · [按年份浏览](../../../../indexes/zh/tencent/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-16

博客介绍 Hy4 flash，总参数 224B（含 64B Engram），每 token 激活 12B，原生多模态、1M 上下文，API 定价显著低于 Hy4（输入 $0.070/百万 token）。架构采用混合注意力、LatentMoE 与 Engram，KV cache 仅为 Hy3 的 1/24；训练用 Hy4 自蒸馏加强化学习，推理结合 megakernels、4-bit 量化与 DFly，解码速度超 150 tokens/s。官方报告在内部基准 WorkIndex 上每任务成本为 Hy4 的 1/20、Hy4 preview 的 1/13，且任务表现略高于 Hy4 preview。

### 用途

可用于评估低成本高吞吐模型选型：了解混合注意力、LatentMoE、Engram 等架构优化如何降低 KV cache，以及 4-bit 量化与 megakernels 对解码速度的影响；博客还列出腾讯内部 WorkBuddy、WeCom、微信支付、王者荣耀等多场景的实测数据，可作企业部署参考。

### 证据与限制

成本与性能数据主要来自腾讯自建基准 WorkIndex、内部盲测（85 名内部用户、259 个任务）及各业务团队自报评测，非第三方独立验证；各业务场景结论仅代表当时官方内部评测结果。免费与五折 API 优惠有时限（至 11 月 30 日）。

[原文](https://hunyuan.tencent.com/hy4-flash)
