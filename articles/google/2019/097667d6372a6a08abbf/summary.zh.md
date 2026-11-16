---
article_id: 097667d6372a6a08abbf
source_content_hash: 89506af509b8053a2915c650c9d7e742e2032219526c43aee6d336997988f608
generated_at: '2026-11-16T12:41:51+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 89506af509b8053a2915
source_anchor: does not require any other user actions or software to be installed
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:41:50+00:00'
  source_content_hash: 89506af509b8053a2915c650c9d7e742e2032219526c43aee6d336997988f608
  reading_scope: full_text
---

# G Suite 基础设备管理为所有桌面设备提供基本覆盖

博客介绍 G Suite 的基础设备管理功能：用户通过任意浏览器在 Windows、Mac、Chrome 或 Linux 设备登录 G Suite 时，设备将自动注册到端点管理，无需安装软件或代理。管理员可在管理控制台查看设备类型、操作系统、首次与最后同步时间，并可远程让用户退出登录。同时新增无端点验证设备的筛选器，帮助部署 Endpoint Verification 和 Context-Aware Access。该功能 2019 年 10 月 29 日开始扩展推出，可能到 2020 年底才覆盖全部域，默认开启，适用于所有 G Suite 版本。

**阅读价值：**帮助管理员了解登录 G Suite 的全部桌面设备情况、识别缺少端点验证的设备，并在设备丢失或被盗时远程退出用户，为部署 Context-Aware Access 做准备。

**证据与限制：**基础设备管理为无代理的轻量信息收集工具，仅提供有限设备属性（类型、型号、OS 版本、同步时间）；更详细数据与控制需使用 Endpoint Verification、Chrome 设备管理、Drive File Stream 或 Google Mobile Management 等服务；推出周期较长，可能至 2020 年底覆盖所有域。

[原文](https://workspaceupdates.googleblog.com/2019/10/fundamental-device-management-admin-controls-comprehensive.html)
