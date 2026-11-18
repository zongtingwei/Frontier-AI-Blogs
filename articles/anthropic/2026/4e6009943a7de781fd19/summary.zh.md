---
article_id: 4e6009943a7de781fd19
source_content_hash: 3f23861a3401ac5f1673992ffa08c6e49fdbb7a7d66b43e45d966af6fad34de6
generated_at: '2026-11-18T03:10:42+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 3f23861a3401ac5f1673
source_anchor: from 90 days to 30 days for high- and critical-severity issues
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-18T03:10:42+00:00'
  source_content_hash: 3f23861a3401ac5f1673992ffa08c6e49fdbb7a7d66b43e45d966af6fad34de6
  reading_scope: full_text
---

# Anthropic 缩短协同漏洞披露（CVD）政策时限

博客宣布 Anthropic 将协同漏洞披露政策的披露窗口从 90 天缩短为：高危及严重漏洞 30 天、其他漏洞 45 天，适用于 2027 年 1 月 1 日及以后报告的漏洞。配套调整包括维护者 15 天无响应即升级至外部协调者，以及补丁发布后 30 天（原 45 天）再公开完整技术细节。调整理由是模型漏洞发现能力提升，同一漏洞被不同模型重复发现的比例上升，旧有时限不再适用。

**阅读价值：**帮助安全研究者、软件维护者和漏洞报告者了解新时限与流程变化，以便据此规划报告与修复时间；维护者还可据此申请 OSS Scanner、Claude for Open Source 等支持项目。

**证据与限制：**新时限仅适用于 2027 年 1 月 1 日后报告的漏洞；活跃利用中的漏洞仍为 7 天窗口，未经人工复核的 AI 发现不在新政策范围内，这些均以博客当时公布的官方政策为准。

[原文](https://www.anthropic.com/research/coordinated-vulnerability-disclosure-timelines)
