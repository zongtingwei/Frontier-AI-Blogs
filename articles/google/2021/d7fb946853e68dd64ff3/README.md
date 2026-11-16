# Cloud Search 为含图片的 PDF 新增 OCR 文本提取支持

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2021.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2021-05-24

博客介绍 Cloud Search 新增基于 OCR 的文本提取功能，支持对含图片的 PDF（如扫描的合同、工程标注文档、客户发票）建立索引并使其可搜索。功能默认开启，但 PDF 必须以 Asynchronous Indexing 模式提交且仅含图片。

### 用途

帮助管理员了解直接索引扫描 PDF 而无需先离线提取文本的方法，提高用户查找扫描文档的效率。

### 证据与限制

仅面向 Google Workspace Enterprise Plus 和 Google Cloud Search 客户，不适用于多数 Business、Education 及 G Suite Basic/Business 版本；须使用异步索引模式且 PDF 仅含图片。

[原文](https://workspaceupdates.googleblog.com/2021/05/optical-character-recognition-support-for-pdfs-cloud-search.html)
