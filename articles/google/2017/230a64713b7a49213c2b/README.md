# GIPHY用Cloud Vision改进GIF台词搜索

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2017.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2017-09-26

GIPHY实习生Bethany Davis将Google Cloud Vision对GIF字幕的OCR结果写入Elasticsearch索引，用Luigi批处理、AWS SQS协调传输，并采用match phrase query保持台词词序。数据处理从逾80小时优化到8小时；A/B实验报告整体点击率提升0.5%，两个长台词查询分别提升32%和31%。

### 用途

提供将图像文字元数据接入搜索的具体流水线，并展示批处理优化、相关性加权和A/B验证在台词及长短语检索中的应用。

### 证据与限制

结果来自单一产品的内部工具和实验，整体增幅有限且不同查询差异明显；未说明样本量、统计显著性或对其他搜索场景的普遍适用性。

[原文](https://blog.google/innovation-and-ai/products/giphy-engineering-intern-goes-gif-stance-google-cloud-vision)
