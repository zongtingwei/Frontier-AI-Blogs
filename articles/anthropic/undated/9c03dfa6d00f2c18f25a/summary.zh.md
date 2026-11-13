---
article_id: 9c03dfa6d00f2c18f25a
source_content_hash: ab94bb109dfbbe7d01099562f47468eccd634f3b90e4cbf680d000d50aa43360
generated_at: '2026-11-13T15:09:50+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ab94bb109dfbbe7d0109
source_anchor: we decided to take steps to implement the ASL-3 Standard in anticipation
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:09:50+00:00'
  source_content_hash: ab94bb109dfbbe7d01099562f47468eccd634f3b90e4cbf680d000d50aa43360
---

# Anthropic ASL-3 部署与安全标准实施报告

报告介绍 Anthropic 依据其负责任扩展政策（RSP）实施 AI 安全等级 3（ASL-3）部署与安全标准的情况。由于 Claude Opus 4 在 CBRN 相关代理评估上明显优于 Claude Sonnet 3.7，且外部红队反馈其表现 qualitatively 不同，公司无法排除达到 ASL-3 门槛的可能，因此作为预防措施在 Claude Opus 4 上首次启用 ASL-3 保护（尚未判定该模型是否确实需要该标准）。部署措施以 Constitutional Classifiers 实时分类器为核心，监控输入输出并拦截与生物武器等威胁模型相关的窄类有害信息，辅以离线监控、HackerOne 合作的赏金计划、威胁情报、基于“jailbreak proliferation”的快速响应和可信用户访问控制；安全措施针对模型权重窃取，包括出口带宽控制、双人授权（物理安全密钥加第二方审批）、端点二进制白名单、加密签名的变更管理等百余项控制，威胁范围覆盖 hacktivists、犯罪组织等，但明确将国家级定向攻击者和高级内部人员排除在外。报告附有 ASL-2/ASL-3 标准全文，并声明初始实施不会完美，将随经验迭代，且未来可能调整或关闭相关措施。

**阅读价值：**可用于了解前沿模型公司如何按 RSP 类政策框架落地安全等级：包括分类器防护、越狱赏金与快速修补流程的具体设计，以及保护模型权重的安全控制清单和威胁建模方法，为企业安全与 AI 治理从业者提供参照。

**证据与限制：**报告为 Anthropic 自述，部署措施的有效性主要基于内部红队与赏金结果，少量潜在有效越狱已被发现；安全标准明确不防御 APT 级与国家级定向攻击；模型能力评估本身耗时且不确定，是否真正需要 ASL-3 仍在判定中。

[原文](https://www-cdn.anthropic.com/807c59454757214bfd37592d6e048079cd7a7728.pdf)
