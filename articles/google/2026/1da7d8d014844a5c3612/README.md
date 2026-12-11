# SynthID Detector 新增 C2PA 内容凭证检查

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-10

博客介绍，SynthID Detector 当时可在检查 Google 及 OpenAI、NVIDIA、Kakao、Apple、HeyGen 等合作伙伴的不可感知 SynthID 水印之外，同时检查上传图片、视频和音频的 C2PA Content Credentials，集中提供更多来源背景。Google Cloud 同日将图片用 Verify AI API 正式开放，把 C2PA 凭证与更广泛的 AI 图片检测合并到单一 API。

### 用途

适合在同一检测流程中核对媒体水印、内容凭证和图片来源线索，也可供企业评估图片检测 API 集成。

### 证据与限制

这只是简短功能公告，未给出检测准确率、覆盖范围或误判数据；Verify AI API 的正式开放仅明确针对图片，不能推及视频和音频。

[原文](https://blog.google/innovation-and-ai/technology/ai/new-updates-to-synthid-detector)
