# Shell、Skills 与上下文压缩：长时间运行智能体的实践技巧

[OpenAI 文章索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-02-11

文章介绍如何结合 Skills、shell 与服务端上下文压缩，让智能体持续完成数据处理、文件更新和应用开发。Skills 按需加载可复用流程，shell 提供执行环境，压缩机制帮助维持长任务连续性；实践建议涵盖明确技能触发条件、加入反例和模板、复用容器及保存交付物。安全设计强调组织与请求两层网络白名单，以及通过 domain_secrets 注入凭据，并以 Glean 的特定评测展示技能组织方式的影响。

### 用途

可作为长任务智能体的工程设计清单，用于改善流程复用、上下文管理、文件交付和受控网络访问。

### 证据与限制

Glean 的准确率与延迟改善来自特定工作流，不能推广为所有智能体的预期收益；技能与上下文压缩也不保证结果正确或执行完全确定。

[原文](https://developers.openai.com/blog/skills-shell-tips)
