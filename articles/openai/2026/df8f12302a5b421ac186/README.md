# OpenAI 为前沿模型提供零数据保留（ZDR）并预览 Private Safety Processing

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-08-19

OpenAI 官方介绍面向符合条件的 API 客户的 Zero Data Retention：请求处理后不保留提示和响应，客户内容不供 OpenAI 人员审查，企业数据未经明确同意不用于训练。由于严重风险可能在多次交互中才显现，官方预览 Private Safety Processing，用自动化系统跨相关交互识别模式并返回有限的 narrowly defined 安全信号，OpenAI 人员即使内容被标记也无法访问。ZDR 部署中内容保留在客户控制的基础设施上；OpenAI 提供存储的选项则用客户控制的密钥加密。2026 年 9 月 22 日更新宣布向 API 客户分阶段推出该功能。

### 用途

帮助评估 ZDR 与跨交互安全监控并存的部署方案：客户可据此了解风险信号的生成与执法判定流程、客户自行调查告警和申诉的路径，以及安全例外情形。

### 证据与限制

为官方预览与计划性更新，Private Safety Processing 当时仅与早期客户测试、分阶段推出，技术白皮书尚未随文发布。存在法定例外：疑似 CSAM 图片即使在 ZDR 部署中也会被保留以供人工审查和报告。

[原文](https://openai.com/index/offering-zero-data-retention-for-frontier-models)
