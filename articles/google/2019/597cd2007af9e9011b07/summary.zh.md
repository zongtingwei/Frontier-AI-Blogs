---
article_id: 597cd2007af9e9011b07
source_content_hash: 9539622be9339c202e8812a3a0e92e401182f94098eb5f8d6ebde9002259769d
generated_at: '2026-11-16T12:43:02+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 9539622be9339c202e88
source_anchor: input addresses, instead of latitude and longitude coordinates, to
  enter the locations
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:43:02+00:00'
  source_content_hash: 9539622be9339c202e8812a3a0e92e401182f94098eb5f8d6ebde9002259769d
  reading_scope: full_text
---

# 管理控制台支持直接输入办公楼宇地址

博客介绍 2019 年 2 月起，G Suite 管理员可在管理控制台用街道地址（而非经纬度坐标）录入办公楼宇位置，支持三种方式：界面直接输入、CSV 批量上传、Building Resources API。填入地址后系统会自动校正房间和资源时区，保证房间洞察仪表板数据准确。

**阅读价值：**管理员可选择适合楼宇数量的录入方式，并了解地址数据将支持的后续智能功能，如跨楼宇自动时区调整和 Calendar 精确导航。

**证据与限制：**时区自动校正依赖地址数据完整性；部分功能（如附近楼宇的会议室推荐）为博客中描述的未来计划而非当时已上线；2019 年 2 月 6 日全面推出，默认开启。

[原文](https://workspaceupdates.googleblog.com/2019/02/easily-enter-building-locations.html)
