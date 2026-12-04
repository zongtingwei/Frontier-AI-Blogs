---
article_id: 941f1b2c78336dd7851d
source_content_hash: 4ce2abcbfa613bb6ae1e921c59871ded153fc514319b69aeea79b8d51fc975d4
generated_at: '2026-12-04T12:18:14+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 4ce2abcbfa613bb6ae1e
source_anchor: only the permission dialog or a host's callback can then approve the
  ask
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-04T12:18:14+00:00'
  source_content_hash: 4ce2abcbfa613bb6ae1e921c59871ded153fc514319b69aeea79b8d51fc975d4
  reading_scope: full_text
---

# Claude Code mods 新增只读工具放行与 person 决策控制

博客介绍 Claude Code mods 的变更：tool.check 事件新增 e.isReadOnly 标记，标识工具上报的只读调用，hook 可直接放行只读调用，其余调用再询问。回答可携带 decider: "person"，此时仅权限对话框或宿主回调能批准请求，无人可询问时调用被拒绝并给出 mod 原因。此外 settings.read hook 现可接收各设置层并改写合并后的设置，使托管 mod 能将组织设置设为上限；先运行的插件跳过 mod hook 时，转录会注明事件与插件名。

**阅读价值：**帮助 mods 开发者实现更细的权限自动化：只读调用免询问、敏感调用强制人工决策，以及用托管 mod 限制组织设置的覆盖范围。

**证据与限制：**基于官方 changelog 的功能描述，仅说明当时引入的行为与接口，未含使用示例或兼容性细节。

[原文](https://claude.com/changelog/claude-code-mods-read-only-check)
