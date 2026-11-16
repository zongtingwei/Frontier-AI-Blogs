# Qwen3.6-27B：270亿参数稠密模型的旗舰级编程能力

[阿里 Qwen 博客索引](../../../../indexes/zh/qwen/README.md) · [按年份浏览](../../../../indexes/zh/qwen/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-04-22

博客介绍 Qwen3.6-27B，一个 27B 参数的开源稠密多模态模型，支持思考与非思考两种模式，可处理图像和视频。官方评测显示其在主要 agentic coding 基准上超越上一代开源旗舰 Qwen3.5-397B-A17B（397B 总参/17B 激活 MoE），如 SWE-bench Verified 77.2 对 76.2、Terminal-Bench 2.0 59.3 对 52.5、SkillsBench 48.2 对 30.0；GPQA Diamond 达 87.8。模型已开放权重于 Hugging Face 和 ModelScope，兼容 OpenClaw、Qwen Code、Claude Code，Alibaba Cloud Model Studio API 当时即将推出。

### 用途

帮助开发者在可广泛部署的 27B 稠密规模上自托管高性能编程模型；评测表格可用于对比稠密与 MoE 基线及闭源模型（如 Claude 4.5 Opus）；提供的配置示例便于接入第三方编程助手。

### 证据与限制

性能数据为官方自报，部分基准使用内部脚手架或修正后的私有测试集（如对 SWE-bench Pro 修正任务后评测），与公开榜单结果可能不可直接比较；部分视觉基准缺少基线分数；API 可用性以官方后续发布为准。

[原文](https://qwen.ai/blog?id=qwen3.6-27b)
