# Box 将图像识别与 OCR 引入云端内容管理

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2017.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2017-09-12

博客介绍 Box 使用 Google Cloud Vision 为图片添加图像标签和 OCR。启用该功能的 Box 文件夹中上传图片时，系统会自动识别文字、生成标签并写入元数据，再将这些信息建立索引供网页应用、合作伙伴集成、Box 平台应用和 API 搜索；原文还介绍 Java 客户端、代理 HTTPS 连接和凭据保护做法。测试案例包括零售图片资产管理、媒体照片批量标注及房地产租约数字化。

### 用途

可参考其把视觉分类、文字识别、元数据索引接入企业内容管理的实现方式，并借鉴代理配置、凭据保密和行业工作流设计。

### 证据与限制

自动标注和文字识别的前提是 Box 中启用了该功能；案例处于 beta 阶段，结果由 Box 客户和官方叙述提供，未给出准确率、吞吐量、成本或独立评估。

[原文](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/box-bringing-image-recognition-and-ocr-cloud-content-management)
