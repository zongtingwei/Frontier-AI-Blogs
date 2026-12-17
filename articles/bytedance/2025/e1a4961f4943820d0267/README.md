# Seed-1.6-Embedding 多模态向量模型发布

[字节豆包 博客索引](../../../../indexes/zh/bytedance/README.md) · [按年份浏览](../../../../indexes/zh/bytedance/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-06-28

博客介绍基于 Seed1.6-Flash 的双塔向量模型 Seed-1.6-Embedding，以 [EOS] 末层隐向量表示文本、图像和视频，支持2048/1024维及跨模态混合检索。训练依次采用纯文本对比学习、千万级图文/视频文本对齐和面向任务的指令微调；官方报告截至6月28日，CMTEB得分75.62，MMEB-V2图像得分77.78，并分别领先图像、视频第二名5.6和20.1分。

### 用途

可用于了解多模态检索模型的双塔设计、三阶段训练、难负样本挖掘与降维方案，并为检索、分类和语义匹配系统的向量模型选型提供当时的榜单参考。

### 证据与限制

性能为官方截至6月28日的自报结果，正文未提供图片表格的完整数据或独立复现；不同维度的实际损失仅称较小。火山引擎 API 与模型 ID 是当时信息，不代表现在仍可用。

[原文](https://seed.bytedance.com/en/blog/built-on-seed1-6-flash-seed-1-6-embedding-launched)
