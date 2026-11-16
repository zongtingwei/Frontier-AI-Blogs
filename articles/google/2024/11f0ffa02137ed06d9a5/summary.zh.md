---
article_id: 11f0ffa02137ed06d9a5
source_content_hash: 15354588b5568fb07f2a1096a5b66f0891a53c7f8c6e556de47a7fc078ac28e8
generated_at: '2026-11-16T11:27:34+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 15354588b5568fb07f2a
source_anchor: we used AI to super-resolve and extract building footprints and heights
  from publicly available, lower-resolution imagery
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:27:33+00:00'
  source_content_hash: 15354588b5568fb07f2a1096a5b66f0891a53c7f8c6e556de47a7fc078ac28e8
  reading_scope: full_text
---

# Open Buildings新增建筑时序与高度数据

博客发布覆盖2016至2023年的Open Buildings 2.5D Temporal Dataset，利用AI对公开的低分辨率Sentinel-2影像进行超分辨率处理，提取建筑存在情况及高度变化，并通过Earth Engine免费提供。此前Open Buildings已在非洲、亚洲、拉丁美洲和加勒比地区绘制18亿栋建筑；新数据展示了加纳城镇扩张及印度尼西亚灾后建筑区域变化，为城市规划、人口估计和公共服务配置提供参考。

**阅读价值：**可结合Earth Engine环境数据分析建筑扩张与灾前灾后变化，为供电优先级、人口分布估计及服务覆盖规划提供空间依据。

**证据与限制：**云量会影响可靠性，极小建筑可能漏检，也存在影像拼接错误和误报。新数据采用带逐像素置信度的栅格而非单栋建筑多边形；18亿栋属于既有项目规模，不能视为新时序数据的独立精度验证。

[原文](https://blog.google/innovation-and-ai/technology/research/open-buildings-ai-powered-maps-for-a-changing-world)
