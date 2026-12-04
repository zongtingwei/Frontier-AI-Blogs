# 拒答响应现在会说明原因

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-05-28

博客介绍，Claude 拒绝请求时，响应中的 stop_details 字段会给出类别（cyber、bio 或 null）和人工可读的解释。应用可据此把不同类型的拒答导向合适的后续步骤，而不必向所有用户显示相同的“死胡同”。

### 用途

开发者可依据拒答类别和解释设计分类路由、提示及后续处理流程。

### 证据与限制

博客仅说明响应字段及其用途，未提供集成示例或实际效果数据。

[原文](https://claude.com/changelog/refusal-stop-details)
