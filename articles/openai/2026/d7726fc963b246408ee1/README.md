# OpenAI 如何保障 OpenClaw 等持久运行智能体的安全

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-12

文章介绍 OpenAI 内部部署持久运行智能体的安全架构：将可信网关与不可信的智能体执行环境分离，并通过网络白名单、文件与进程隔离、凭据代理建立硬性边界。官方还说明其对所有智能体动作强制自动审查，为智能体配置独立身份并记录完整活动；当时公司已有超过五百个后台主动运行的智能体，OpenClaw Enterprise 仍处于试点阶段。

### 用途

可供企业设计长期自主运行智能体时参考，尤其适合梳理控制平面隔离、凭据保护、权限约束、身份审计与日志访问控制。

### 证据与限制

这是内部部署经验与配置示例，未提供安全攻击测试结果或量化生产率评估；模型审查并非安全保证，示例白名单与路径也需按实际工作负载调整。

[原文](https://developers.openai.com/blog/securing-persistent-agents-like-openclaw-at-openai)
