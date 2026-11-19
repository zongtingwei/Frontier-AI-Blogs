# 腾讯发布 Hy4 flash：面向日常办公的高速低成本模型

[腾讯混元 博客索引](../../../../indexes/zh/tencent/README.md) · [按年份浏览](../../../../indexes/zh/tencent/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-16

博客介绍腾讯 Hy 系列新模型 Hy4 flash，总参数 2240 亿（含 640 亿 Engram 参数）但激活参数仅 120 亿，支持多模态输入和最长 100 万 token 上下文。定价约每百万输入 token 0.070 美元、输出 0.281 美元，缓存输入 0.003 美元。模型采用混合注意力、LatentMoE 和 Engram 架构，KV cache 为 Hy3 的 1/24、Hy4 的 1/6；结合 megakernel、4-bit 量化和 DFly 技术，解码速度超过每秒 150 token。基于内部 WorkIndex 基准（含幻灯片制作、文档编辑、表格修复、音视频处理等任务），每任务成本约为 Hy4 Preview 的 1/13、Hy4 的 1/20、DeepSeek-V4.1-Flash-1017 的 1/8；85 名内部用户 259 项任务的盲评中满意度接近 Claude Haiku 5.5，任务完成时间最短。当时已在腾讯云 TokenHub、WorkBuddy、元宝、企业微信等平台提供，并计划开源。

### 用途

可用于评估该模型在文档处理、幻灯片生成、深度研究等日常办公任务的成本与速度权衡；其混合注意力、LatentMoE、Engram 架构和 4-bit 量化、megakernel 推理优化等工程选择可作为低成本大规模部署的技术参考。

### 证据与限制

性能与成本数据来自腾讯自报的内部基准 WorkIndex 和内部员工盲评，非独立第三方验证；与 DeepSeek-V4.1-Flash-1017 的对比采用 Max 档高峰定价；博客所称满意度与速度优势仅覆盖 27 类 259 项任务场景；免费与五折优惠截至 2026 年 11 月 30 日，后续定价可能变化。

[原文](https://www.tencent.com/tencent-launches-hy4-flash-to-power-high-speed-cost-efficient-ai-deployment-for-everyday-workflows)
