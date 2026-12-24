---
article_id: e3e6b7a6d6598b9ecb14
source_content_hash: 395f8ffe494d894204d0e3dffaccf1b50db03e480edad96ea22a1ce900988837
generated_at: '2026-12-24T02:04:35+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 395f8ffe494d894204d0
source_anchor: 594 projects have enrolled, and their maintainers have patched 21,337
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-24T02:04:35+00:00'
  source_content_hash: 395f8ffe494d894204d0e3dffaccf1b50db03e480edad96ea22a1ce900988837
  reading_scope: full_text
---

# OSS Scanner 早期结果：594 个开源项目补丁率与报告准确率数据

博客介绍 Anthropic 的自愿加入式开源漏洞扫描工具 OSS Scanner 的早期数据：594 个项目加入，截至 2026 年 12 月 15 日发送 85,077 份报告，维护者修复了其中 25%，高/危等级修复率为 36%，中位修复时间 6.6 天（高危 4.7 天）。外部专家复核显示 99% 的高/危发现符合其 CVD 标准，严重度评级与专家一致率 78%；84% 的报告附带至少一个 Claude 审核过的补丁，未修改合并的 Claude 补丁 14 天内回滚率仅 0.2%。估计 API 成本共 870 万美元，约每份报告 79 美元。

**阅读价值：**了解自动化漏洞发现、严重度评级与补丁生成的实际效果数据，以及维护者反馈驱动的新功能（GitHub Security Advisory 报告、依赖风险通知、严重度截断等）和误报率、补丁质量的量化评估方法。

**证据与限制：**数据来自官方自报，基于自愿加入的项目，可能存在自选偏差（更积极的维护者修复率更高）；补丁质量对比可能有混杂因素（维护者自行处理更难的漏洞）；同一版本扫描结果间波动约 11%；无发现通知不代表项目没有漏洞。

[原文](https://www.anthropic.com/research/oss-scanner-dec-2026)
