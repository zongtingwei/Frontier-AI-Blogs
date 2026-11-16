---
article_id: 9050b1a7b7b9cb3ac3e8
source_content_hash: b9b597af21526b1a64e204218710da1ec0c7dbe61880fca1629dbc022b6490e0
generated_at: '2026-11-16T12:43:41+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: b9b597af21526b1a64e2
source_anchor: Beginning today, admins can also use the Security Investigation tool
  to view VirusTotal reports to gain richer information regarding Gmail event logs
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:43:41+00:00'
  source_content_hash: b9b597af21526b1a64e204218710da1ec0c7dbe61880fca1629dbc022b6490e0
  reading_scope: full_text
---

# VirusTotal 与安全调查工具集成

博客介绍管理员可在 Security Investigation tool 中查看 Gmail 事件的 VirusTotal 报告，以补充文件识别、威胁信誉和时间扩散信息；Enhanced 版本还提供多角度检测、相关 IOC、交互式威胁图和元数据等。VirusTotal 仅在管理员选择查看报告后接收文件附件哈希，且该数据会与更广泛的安全社区共享。

**阅读价值：**可用于进一步调查可疑附件、账号异常和潜在恶意软件，辅助判断威胁关联与处置优先级。

**证据与限制：**VirusTotal 在此作为调查层，不直接负责检测或告警；报告版本、权限和付费订阅决定可见内容，功能仅面向部分 Enterprise 和 Education 版本。博客示例不等于确认设备感染或恶意性。

[原文](https://workspaceupdates.googleblog.com/2021/10/virustotal-security-investigation-tool-integration.html)
