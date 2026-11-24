# Gemini API 推出文件切片控制功能

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-23

Google 在 Gemini API（Google AI Studio 和 Gemini 平台）上线文件切片控制，并新增 Microsoft Office 与 OpenDocument 格式的原生文件上传支持。用户可指定 PDF 页码范围与分辨率、电子表格的工作表与单元格范围、视频时间段与帧率、音频时间段等，仅对需要的部分计费 token。博客介绍该功能适用于所有 Gemini 4 模型，支持在 function response 中由 agent 指定检查范围，并可先低成本浏览再高分辨率细看。

### 用途

开发者可据此按页、按单元格、按时间段切片处理文档、表格、视频和音频，减少本地文件转换和渲染负担，降低多轮 agent 工作流中的 token 开销。

### 证据与限制

引用的 Vercel 和 LiteLLM 数据为合作方自报结果（如 LiteLLM 称切片使 prompt token 减少 67% 和 33%），仅为其测试环境中的数字。原有文件大小和页数限制仍适用于上传文件。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/file-slicing-controls)
