---
article_id: 05db8ce19b960411a866
source_content_hash: 6ab7c86f5ad67e759171439197aa710f85d69ad7ef2d8c72b0bee2b91c22c0e0
generated_at: '2026-11-13T08:17:56+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: a0b58c1884444e
source_anchor: One sub-agent handles memory retrieval, pulling from a bank of information
validation: schema, Chinese text, exact source anchor, source version
---

# Greptile 使用 Claude Agent SDK 构建自主调查式代码审查

文章介绍 Greptile 用 Claude Agent SDK 替代固定流程编排，让代码审查代理根据新线索自主追查相似函数、提交历史及拉取请求背景。当时系统运行于 Opus 4.5，借助子代理检索团队规范和项目记忆，并用 hooks 确保检查每个变更文件；公司报告缓存命中率接近90%，降低成本，也让工程团队更专注于审查工具开发。

**阅读价值：**为代码审查代理设计提供具体参考：将动态调查、上下文记忆与确定性的文件覆盖检查结合，并通过缓存控制部署成本。

**证据与限制：**缓存命中率不等于缺陷检出率；成本和开发提速主要为企业自报，单个缺陷案例及客户评价不能替代系统性准确率、漏报率和误报率评估。

[原文](https://claude.com/customers/greptile)
