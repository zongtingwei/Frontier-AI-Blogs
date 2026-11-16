# Open Buildings新增建筑时序与高度数据

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-09-19

博客发布覆盖2016至2023年的Open Buildings 2.5D Temporal Dataset，利用AI对公开的低分辨率Sentinel-2影像进行超分辨率处理，提取建筑存在情况及高度变化，并通过Earth Engine免费提供。此前Open Buildings已在非洲、亚洲、拉丁美洲和加勒比地区绘制18亿栋建筑；新数据展示了加纳城镇扩张及印度尼西亚灾后建筑区域变化，为城市规划、人口估计和公共服务配置提供参考。

### 用途

可结合Earth Engine环境数据分析建筑扩张与灾前灾后变化，为供电优先级、人口分布估计及服务覆盖规划提供空间依据。

### 证据与限制

云量会影响可靠性，极小建筑可能漏检，也存在影像拼接错误和误报。新数据采用带逐像素置信度的栅格而非单栋建筑多边形；18亿栋属于既有项目规模，不能视为新时序数据的独立精度验证。

[原文](https://blog.google/innovation-and-ai/technology/research/open-buildings-ai-powered-maps-for-a-changing-world)
