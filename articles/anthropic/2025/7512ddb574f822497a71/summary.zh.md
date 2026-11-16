---
article_id: 7512ddb574f822497a71
source_content_hash: 78a9e6ed65f519bdff7e9e2c36fc05e0b2b68f1b6bf3c1d17647be8355331b78
generated_at: '2026-11-16T06:34:01+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 78a9e6ed65f519bdff7e
source_anchor: we proactively decided to launch it under the ASL-3 Standard
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T06:34:01+00:00'
  source_content_hash: 78a9e6ed65f519bdff7e9e2c36fc05e0b2b68f1b6bf3c1d17647be8355331b78
  reading_scope: full_text
---

# Anthropic 启用 AI 安全等级 3（ASL-3）防护措施

Anthropic 宣布在发布 Claude Opus 4 时按 ASL-3 标准部署：在尚未确定该模型是否确实需要 ASL-3 防护的情况下，出于谨慎、依照其负责任扩展政策（RSP）主动采用更高等级标准。部署措施聚焦防范 CBRN 相关滥用，采用 Constitutional Classifiers 实时分类器、越狱检测监控与漏洞赏金计划等三部分方法；安全措施包括 100 余项控制，重点保护模型权重，其中初步实施了出站带宽限制以防权重外泄。官方称预生产测试显示可大幅降低越狱成功率，且计算开销适中。

**阅读价值：**了解前沿模型部署时的安全标准升级逻辑、CBRN 防护的具体技术方案（分类器、检测、迭代防御）以及模型权重防盗的实践控制，可为同类安全框架设计提供参考。

**证据与限制：**这是 Anthropic 对其自身安全措施的企业自报描述。ASL-3 部署措施不针对非 CBRN 问题、非通用越狱，也不以阻止提取常见单条公开信息为目标（可能附带阻止）；该范围限定不适用于保护模型权重的安全控制。分类器效果基于预生产测试，措施可能产生误报，需持续迭代；官方亦表示可能在未来评估后移除或调整 ASL-3 防护。

[原文](https://www.anthropic.com/news/activating-asl3-protections)
