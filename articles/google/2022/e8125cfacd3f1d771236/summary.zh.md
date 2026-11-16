---
article_id: e8125cfacd3f1d771236
source_content_hash: 5b42f4a912a59efa64aeef0bd25d1805351fd4132a85e464081857985795fc1f
generated_at: '2026-11-16T11:52:35+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 5b42f4a912a59efa64ae
source_anchor: We’re now adding several new features to the IDE to help achieve functional
  parity
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:52:35+00:00'
  source_content_hash: 5b42f4a912a59efa64aeef0bd25d1805351fd4132a85e464081857985795fc1f
  reading_scope: full_text
---

# Apps Script 新版 IDE Script Editor 功能补齐

新版 Google Apps Script IDE 增加四项功能，以接近旧版 IDE：Script Properties、Add-on Testing、Time Zone Setting 和 Rhino Debugging。新编辑器可创建、编辑和删除最多 50 个脚本属性，测试插件，设置脚本及执行时区，并在 V8 调试器中调试 Rhino 子程序；不兼容 V8 的代码会收到警告。

**阅读价值：**适合 Apps Script 管理员和开发者迁移到新版 IDE 时继续使用脚本配置、插件测试、时区管理和旧版 Rhino 调试能力。

**证据与限制：**Rhino 调试是在 V8 调试器中的兼容支持，不表示代码已迁移到 V8；不兼容代码仍会警告。功能默认开启但采用渐进 rollout，博客没有提供调试覆盖范围或迁移成功率评测。

[原文](https://workspaceupdates.googleblog.com/2022/04/apps-script-integrated-development-enviornment-improvements.html)
