---
article_id: ad5d31ec7383508e6735
source_content_hash: 34a6518007fff2da0a26fa9a002d5709dcbbff3d817730ed4f0ec12831030dc0
generated_at: '2026-12-15T03:52:28+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 34a6518007fff2da0a26
source_anchor: You can now require your manual approval before any individual action
  step runs
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-15T03:52:28+00:00'
  source_content_hash: 34a6518007fff2da0a26fa9a002d5709dcbbff3d817730ed4f0ec12831030dc0
  reading_scope: full_text
---

# Workspace Studio 增加逐步审批、Gmail 标签触发和 webhook 标头

博客介绍，Google Workspace Studio 为流程新增逐步审批、Gmail 自定义标签触发、webhook 自定义 HTTP 标头及审批页无限滚动。单个操作可开启默认关闭的“My approval required”，显示审批标记、暂停执行并覆盖自动审批；webhook 每步最多50组静态明文标头键值，值会静态加密且排除在执行活动和错误日志之外，需审批时卡片显示 URL 和实际标头。Gmail 自定义标签按字母列于内置标签下方，但只有新邮件到达时由过滤器自动加标签才会触发流程。

**阅读价值：**可让常规步骤保持自动化，同时人工复核外发邮件、关键记录更新或外部端点调用；还能复用现有 Gmail 过滤体系，并连接需要认证标头或自定义元数据的内部及第三方 API。

**证据与限制：**手动给现有邮件加标签不会触发；标头不支持动态变量，空白行保存时删除，重复键发送最后一行的值。除 webhook 外的新功能继承现有 Studio 政策且无新管理员控制；webhook 仍受默认关闭的管理员设置和 URL 白名单约束。当时标记为已可用，适用范围包括所列 Business、Enterprise、Education 版本，以及 Google AI Pro for Education、Teaching and Learning、Google AI Ultra for Business 和 AI Expanded Access 等附加方案。

[原文](https://workspaceupdates.googleblog.com/2026/12/more-control-over-workspace-studio-flows-with-per-step-approvals-custom-Gmail-label-triggers-and-webhook-headers.html)
