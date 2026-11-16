---
article_id: 5acd26f7ea94eee16a39
source_content_hash: 46b961dc2aba236159abacff2bebda181a24b528c1bb92cae17e4679d677e818
generated_at: '2026-11-16T12:44:38+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 46b961dc2aba236159ab
source_anchor: an employee who adds a work account to a new device will be asked if
  the organization owns that device
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:36+00:00'
  source_content_hash: 46b961dc2aba236159abacff2bebda181a24b528c1bb92cae17e4679d677e818
  reading_scope: full_text
---

# Android 6.0 (Marshmallow) 简化公司自有设备设置

博客介绍当时更新后的EMM方案：管理员控制台新增选项，可为运行Android 6.0 (Marshmallow)的公司自有设备启用管理；员工添加工作账号时确认设备归属后，Google Apps Device Policy应用会自动安装并完成设备和账号配置。设备随后受完整MDM和MAM管理，支持密码要求、远程清除、限制无线网络设置、屏幕截图、USB文件传输、账号创建和恢复出厂等。同时对运行5.x (Lollipop)的用户自有设备简化了账号设置流程，Device Policy应用改为自动安装激活。

**阅读价值：**帮助管理员了解公司自有Android设备的一键式配置流程及可用的设备和应用管理控制项，便于在域或OU级别启用。

**证据与限制：**基于2015年官方公告，针对当时的Android 6.0和5.x设备；功能在数周内渐进发布。

[原文](https://workspaceupdates.googleblog.com/2015/10/setting-up-company-owned-devices-now.html)
