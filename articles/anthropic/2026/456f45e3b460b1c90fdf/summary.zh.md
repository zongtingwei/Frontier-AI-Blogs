---
article_id: 456f45e3b460b1c90fdf
source_content_hash: 8f394c6812cc532469af189c3cea86a2e2d8937a1792bf610ddd269e900403a7
generated_at: '2026-12-13T12:35:15+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 8f394c6812cc532469af
source_anchor: find more than ten thousand high- or critical-severity vulnerabilities
  across the most systemically important software
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:35:15+00:00'
  source_content_hash: 8f394c6812cc532469af189c3cea86a2e2d8937a1792bf610ddd269e900403a7
  reading_scope: full_text
---

# Project Glasswing 首次进展报告：用 Claude Mythos Preview 批量发现漏洞

博客介绍 Project Glasswing 启动一个月的进展：约50家合作方使用 Claude Mythos Preview 在关键软件中发现超过一万个高或危重级别漏洞，多个合作方报告漏洞发现速度提升十倍以上；Cloudflare 报告发现2,000个漏洞（其中400个为高或危重级别）。Anthropic 另扫描了1,000多个开源项目，Mythos Preview 估计发现6,202个高或危重级别漏洞，其中1,752个经六家独立安全研究公司评估，90.6%为真实漏洞，62.4%确认为高或危重级别。博客指出瓶颈已从发现漏洞转移到人工验证、披露与修补，并给出开发者与网络防御者的应对建议。

**阅读价值：**可了解 AI 辅助漏洞发现的真实规模与验证后准确率数据、协调漏洞披露流程细节，以及官方对开发者和网络防御者的具体加固建议（缩短补丁周期、强化默认配置、启用多因素认证等）；还介绍了 Claude Security 公测、Cyber Verification Program 及开源扫描工具的当时情况。

**证据与限制：**数据均为 Anthropic 及合作方（Cloudflare、Mozilla、Oracle 等）自报，部分漏洞计数依赖 Claude 自身严重性评估；多数发现仍在90天披露窗口内，补丁数量尚少（530个高或危重级别漏洞中仅75个已修补）；Mythos Preview 未公开发布，第三方基准结果不可独立复核；博客中的防御建议属一般性参考，不构成对特定系统安全效果的保证。

[原文](https://www.anthropic.com/news/glasswing-initial-update)
