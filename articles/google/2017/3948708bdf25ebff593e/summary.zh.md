---
article_id: 3948708bdf25ebff593e
source_content_hash: 61a99b12cdb81a6f22c942bd26300aa4d01a94b9dab320a29a5f176766fa3f02
generated_at: '2026-11-16T13:13:04+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 61a99b12cdb81a6f22c9
source_anchor: When an event specified in a rule occurs on a device within your organization
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:13:02+00:00'
  source_content_hash: 61a99b12cdb81a6f22c942bd26300aa4d01a94b9dab320a29a5f176766fa3f02
  reading_scope: full_text
---

# G Suite移动管理新增移动设备自动规则

博客介绍 G Suite Mobile Management 的设备事件规则：管理员可为设备事件配置自定义触发条件和动作，事件发生后由系统自动执行。示例包括设备注册时批准设备、安装特定应用后阻止企业数据访问，以及屏幕解锁失败超过五次或发现可疑活动时选择阻止访问或擦除账户。自定义规则此前需要脚本和 API；该功能当时仅适用于 G Suite Enterprise。

**阅读价值：**管理员可把重复的移动设备处置流程自动化，例如按注册、应用安装、解锁失败次数或可疑活动触发响应。

**证据与限制：**“阻止访问/擦除账户”在原文中是可选动作，并非必然同时执行；功能当时仅面向 Enterprise 版本，且发布说明为逐步推出。

[原文](https://workspaceupdates.googleblog.com/2017/07/set-automated-rules-for-mobile-devices.html)
