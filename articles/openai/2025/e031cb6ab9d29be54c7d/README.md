# Mercari 用 GPT-4o mini 优化商品刊登与卖家支持案例

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-02-27

Mercari 于2023年10月上线 Mercari AI Assistant，先用 GPT-4 离线分析各品类优质刊登的关键属性，再用 GPT-3.5 Turbo 对活跃刊登实时给出改进建议，官方报告用户平均销量出现统计显著提升。2024年9月推出的 AI Listing Support 由 GPT-4o mini 驱动，用户上传照片后即可获得品类建议和自动生成的标题与描述；从 GPT-4 迁移到 GPT-4o mini 降低了成本和延迟，并支持每件商品多张图片以提升生成质量。博客介绍该功能每分钟生成数百条 AI 辅助刊登，转化率明显提高，经验不足的卖家反馈更有信心。

### 用途

展示电商平台用多模型组合（离线分析+在线建议）优化商品信息、以及用图片直接生成完整刊登流程的具体实现路径和上线节奏（约两个月从概念到发布），可作为企业接入 LLM 简化用户操作流程的参考案例。

### 证据与限制

销量提升、转化率和用户反馈均为 Mercari 官方自报数据，博客未给出统计口径或对照细节；功能效果与成本数据反映博客发布时的情况，不代表当前仍如此运行。

[原文](https://openai.com/index/mercari)
