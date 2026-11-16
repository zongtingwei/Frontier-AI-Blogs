# Gemini Omni 1.1 Flash 发布：视频场景扩展、首尾帧控制与 4K 输出

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-08-27

博客介绍 Gemini Omni 1.1 Flash 生成视频模型的新控制能力：场景扩展可分析最多 10 秒前文（此前仅引用最后一秒），以 10 秒为增量续拍，累计最长 40 秒；支持指定首帧与尾帧生成过渡；360p 草稿生成速度比标准 720p 快最多 60%、成本约三分之一（官方自报的吞吐对比）；可输出 1080p/4K；多模态输入最多引用 3 秒视频维持角色一致性。客户 Adobe、Figma Weave、GMI Cloud、Runway 通过 Agent Platform API 使用该模型。

### 用途

开发者可据此设计长叙事视频工作流：用 360p 低成本起草迭代，再用首尾帧控制和 4K 上采样产出成品；官方文档与 cookbook 提供接入示例。

### 证据与限制

速度与成本数字为官方吞吐对比口径；客户评价为厂商自述；具体定价以博客附表为准，可用性随发布节奏变化。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/build-with-gemini-omni-1-1-flash)
