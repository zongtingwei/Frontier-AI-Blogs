---
article_id: 4f12ae7552509fd81ccd
source_content_hash: 8241fef778baca7968dcdc162354bda6b43afc23d0b91208ed113b5fa87a7e03
generated_at: '2026-11-16T12:44:30+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 8241fef778baca7968dc
source_anchor: some web applications will require a manual review. Until the review
  is complete, users will not be able to approve the data permissions
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:29+00:00'
  source_content_hash: 8241fef778baca7968dcdc162354bda6b43afc23d0b91208ed113b5fa87a7e03
  reading_scope: full_text
---

# Google 更新开发者身份规范与 Web 应用注册审核流程

博客介绍针对一起滥用 OAuth 授权基础设施的钓鱼攻击后，Google 补充的防护措施：更新应用身份规范，应用名称须唯一、不得仿冒他人，并改进发布流程、风险评估系统与用户同意页以检测误导性应用身份；对请求用户数据的新 Web 应用加强风险评估，部分应用需人工审核，审核完成前用户无法授权数据权限（显示错误信息），审核请求预计3-7个工作日处理。开发者在审核前可用项目所有者/编辑者账户测试并添加测试者。

**阅读价值：**开发者可据此规划发布时间：注册或修改应用属性时可能遇到错误提示，请求用户数据的 Web 应用可能需等待人工审核才能公开。

**证据与限制：**为2017年政策与流程调整公告，具体审核时限与规则以当时官方文档为准。

[原文](https://workspaceupdates.googleblog.com/2017/05/updating-developer-identity-guidelines.html)
