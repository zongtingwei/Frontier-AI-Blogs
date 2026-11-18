---
article_id: d5573ba16dbcad801d8c
source_content_hash: 023c537bb109f6c842ee93844c9b79b6f5a5a41b3629151826cb114b0cc8ce40
generated_at: '2026-11-18T03:09:53+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 023c537bb109f6c842ee
source_anchor: Each of these layers is implemented assuming another layer could miss
  an edge case
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-18T03:09:53+00:00'
  source_content_hash: 023c537bb109f6c842ee93844c9b79b6f5a5a41b3629151826cb114b0cc8ce40
  reading_scope: full_text
---

# Gemini代理的五层纵深防御机制

博客以核查389美元电费为例，拆解Gemini代理的五层防护：硬件隔离microVM、覆盖输入、模型和外链的提示注入防御、检查命令和文件的Policy Guardian、实时审查高影响动作的Action Safety Agent，以及登录等敏感步骤的用户接管。官方称，发布前红队用文档、邮件和网页中的隐藏注入测试泄密、绕过确认和沙箱滥用，并将发现转为持续自动化测试。

**阅读价值：**可用于梳理代理系统在运行隔离、不可信内容处理、代码执行、外部动作和人工接管上的控制分工，也为设计红队场景与持续回归测试提供具体参考。

**证据与限制：**文章描述的是官方架构与设计目标，不是独立安全认证；明确承认没有检测器能捕获所有注入，因此仍依赖确定性外链规则、确认和多层兜底。红队测试及持续审查不能证明新能力或边缘攻击均被阻断。

[原文](https://blog.google/security/how-geminis-defense-in-depth-approach-works)
