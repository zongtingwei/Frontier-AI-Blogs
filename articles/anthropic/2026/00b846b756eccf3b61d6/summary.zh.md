---
article_id: 00b846b756eccf3b61d6
source_content_hash: 2d2efebbcaac490fda08e58489c138ff085f426c5faef093e19131faa303d45b
generated_at: '2026-12-04T12:15:57+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 2d2efebbcaac490fda08
source_anchor: Certified queries and live sharing are in beta.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:15:56+00:00'
  source_content_hash: 2d2efebbcaac490fda08e58489c138ff085f426c5faef093e19131faa303d45b
  reading_scope: full_text
---

# Claude Dashboards 更名 Claude Data 并正式发布

博客介绍，Claude Dashboards 更名为 Claude Data 并正式发布，因为功能已不限于仪表板：Claude 可依据指标起草数据故事或旁白视频，由用户审阅后分享；仪表板支持遵循设计系统、缓存加速、分别设置刷新周期，以及变更追踪和版本回退。认证查询与实时共享处于测试阶段，前者让数据团队认证统一查询并给相关图表添加认证标记，后者让没有底层连接器权限的同事查看已批准查询的最新结果，但不能借分享者权限运行其他查询。当时该功能覆盖所有付费方案的网页、桌面和移动端，需要数据仓库或 CRM 等数据连接器；Team 默认开启，Enterprise 于 11 月 20 日默认开启，管理员可随时在组织设置中调整。

**阅读价值：**可用于把指标整理为可审阅的仪表板、数据故事和视频，并通过认证查询、权限隔离及版本记录规范团队的数据分享和治理。

**证据与限制：**认证查询和实时共享当时仍为测试功能；使用前必须配置数据连接器，实时共享仅展示已批准查询的结果。Enterprise 默认开启日期未给出年份，管理员也可以更改默认设置。

[原文](https://claude.com/changelog/claude-data-generally-available)
