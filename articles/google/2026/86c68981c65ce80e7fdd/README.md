# Gemini API 扩大文件输入限制并支持云存储与外部链接

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-01-12

博客介绍 Gemini API 当时新增的公开 HTTPS 链接、签名链接和 GCS 对象注册输入方式，可直接读取现有存储中的文件，减少后端下载转发及重复上传。GCS 文件注册后可跨请求复用，注册需要具有存储桶读取权限的 OAuth 身份。内联数据的最大载荷从20MB提高到100MB，按 base64 编码后的大小计算，具体限制随数据类型变化。

### 用途

可据此为多模态应用选择文件接入方式：现有云存储采用链接或 GCS 注册，较小的即时输入采用内联数据，以减少中转存储和传输步骤。

### 证据与限制

100MB 并非所有数据类型统一适用的原始文件大小上限。GCS 注册有身份与读取权限要求；原文提及原有 Files API 文件仅保留48小时，但未宣称这一保留规则被整体取消，也未提供吞吐量或延迟实测。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-new-file-limits)
