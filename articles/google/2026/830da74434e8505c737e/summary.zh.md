---
article_id: 830da74434e8505c737e
source_content_hash: d059b5bd40b432535c5bad7143ab024e050fdfa5bc3488e0315611d68f2debb6
generated_at: '2026-12-24T02:04:44+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d059b5bd40b432535c5b
source_anchor: flip the home-screen toggle from Chat to Task, and tell Gemini
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-24T02:04:44+00:00'
  source_content_hash: d059b5bd40b432535c5bad7143ab024e050fdfa5bc3488e0315611d68f2debb6
  reading_scope: full_text
---

# Gemini 任务功能上线：可代打电话、比价购物和管理日程

博客介绍 Gemini 新的任务（Task）功能，基于 Gemini 4 Hydrogen 模型，向美国、日本、韩国、加拿大、澳大利亚和印度用户免费开放。文中列举官方作者的实际用例：Gemini 可同时致电两家经销商预约汽车保养并写入 Google 日历、分析电费账单找出热泵在峰价时段运行、借助 Shopping Graph 和 Google Pay 完成比价购物并用优惠码省了10美元、通过 RCS 短信向 Instacart 添加食材、转发学校邮件到 gemini@google.com 自动登记日程。安全方面，任务在 Google Cloud Agent Compute Engine 的硬件隔离虚拟机沙箱中运行，含提示注入过滤和 Safe Browsing，支付采用 AP2 协议并支持预设消费上限。

**阅读价值：**了解 Gemini 任务功能的具体用法（首页切换到 Task、短信验证步骤、邮件转发地址）及可接入的 60 多个应用，用于评估将其用于预约、账单分析、购物和日程管理等日常事务自动化。

**证据与限制：**高级功能首先在美国推出；官方承认未消除所有错误，部分网站上 Gemini 可能中途把操作交还给用户完成；通话时 Gemini 会表明 AI 身份，商家可选择退出；博客用例为作者个人经历，不代表所有用户都能获得同样结果。

[原文](https://blog.google/innovation-and-ai/products/gemini-app/tasks-in-gemini-free-new-features)
