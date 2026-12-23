---
article_id: e3e6b7a6d6598b9ecb14
source_content_hash: ddc197b1b2edc5224845b9f4299f4b080709f7cdfcb05262d24643934b560f7a
generated_at: '2026-12-23T01:39:15+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ddc197b1b2edc5224845
source_anchor: 594 projects have enrolled, and their maintainers have patched 21,337
  scanner-reported issues
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:39:15+00:00'
  source_content_hash: ddc197b1b2edc5224845b9f4299f4b080709f7cdfcb05262d24643934b560f7a
  reading_scope: full_text
---

# OSS Scanner 早期结果与更新：开源漏洞扫描的修复率、准确率与补丁质量

博客介绍了 Anthropic 于 2026 年 10 月推出的自愿加入式开源漏洞扫描工具 OSS Scanner 的早期数据：594 个项目注册，维护者已修复 21,337 个扫描器报告的问题；截至 12 月 15 日共发送 85,077 份报告，总体修复率 25%，高和严重级别报告中 36% 已修复，中位修复时间为 6.6 天（严重级别 4.7 天）。外部专家审查显示 99/100 的高和严重级别发现符合其 CVD 标准，严重度评级与专家一致的占 78%。84% 的报告附带至少一个经 Claude 审核的补丁，未修改合并的 Claude 补丁仅 0.2% 在 14 天内被回滚，低于维护者自写补丁的 2.3%。博客还介绍了 GitHub Security Advisories 报告、依赖风险通知、自定义报告与补丁指南、严重度阈值等新功能，以及平均每份报告约 79 美元的 API 成本。

**阅读价值：**了解自动化漏洞发现与披露流程的量化效果：修复率、修复时长、扫描 thoroughness、误报率、补丁接受与回滚数据，以及每份报告的成本估算。开源维护者可据此评估是否加入该工具、如何配置威胁模型、严重度阈值和报告/补丁指南；安全团队可参考其 CVD 流程、专家验证方法和补丁质量评估指标设计自己的自动化漏洞报告工作流。

**证据与限制：**维护者自行选择加入扫描，修复率可能存在自选择偏差；补丁质量对比可能受混淆因素影响（维护者往往自己处理更复杂的 bug）；扫描同版本同代码的结果波动约 11%；严重度评级是判断性的，扫描器会高估或低估；低严重度发现更可能是普通 bug 或加固建议；无发现通知不代表项目没有漏洞。工具于 2026 年 12 月报告时尚未针对成本优化，尚不能完全自动化补丁，修复仍常需人工介入。

[原文](https://www.anthropic.com/research/oss-scanner-dec-2026)
