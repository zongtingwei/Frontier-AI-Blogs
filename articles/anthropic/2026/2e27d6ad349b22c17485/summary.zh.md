---
article_id: 2e27d6ad349b22c17485
source_content_hash: 90328e90f2fcffb646ff58e64015f8a83482570834b9296586aa8c20a46fb80c
generated_at: '2026-12-10T07:39:42+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 90328e90f2fcffb646ff
source_anchor: Saved settings are kept, so a blocked tool or connector stays
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-10T07:39:42+00:00'
  source_content_hash: 90328e90f2fcffb646ff58e64015f8a83482570834b9296586aa8c20a46fb80c
  reading_scope: full_text
---

# Microsoft 365 连接器写入工具将默认开启

从 12 月 9 日起，对于 11 月 9 日前首次添加 Microsoft 365 连接器的符合条件的 Team 和 Enterprise 组织，原本默认关闭且未被管理员阻止的写入工具将逐步以“Always ask”开启。已阻止的工具或连接器保持阻止；若设为“Always allow”，Claude 可能不再询问，包括在“Automatically approve”模式及部分定时任务中。管理员可在 Connectors 审查并阻止工具，保存后未阻止工具立即开启，成员此前的 Always allow 选择也可能生效。

**阅读价值：**组织可据此在变更前盘点写入权限，明确需要阻止的工具，并复核成员既有自动允许设置，避免未预期的写入操作。

**证据与限制：**变更仅针对指定计划、添加日期和未被阻止工具的组织范围；Always allow 可能跳过人工确认，定时任务等场景需单独检查权限风险。

[原文](https://claude.com/changelog/microsoft-365-write-tools-turning-on)
