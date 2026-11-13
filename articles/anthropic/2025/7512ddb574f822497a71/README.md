# 为Claude Opus 4启用AI安全等级3防护

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-05-22

Anthropic介绍在尚未确定Claude Opus 4是否达到相关能力阈值时，主动按ASL-3标准部署，以提前准备更强防护。部署措施聚焦化学、生物、放射性与核武器相关的端到端滥用及通用越狱，结合Constitutional Classifiers、监测和持续修补。权重安全方面采用100多项控制，包括双人授权和初步出站带宽限制，主要面向能力较强的非国家攻击者。

### 用途

为前沿模型分级部署、实时输入输出防护和模型权重保护提供工程参考，并明确不同措施对应的威胁范围。

### 证据与限制

启用ASL-3不代表已确认模型跨越能力阈值，也不覆盖所有滥用或越狱；防护效果主要来自官方测试描述，误拦截及安全控制成熟度仍需持续改进。

[原文](https://www.anthropic.com/news/activating-asl3-protections)
