---
article_id: 78fb2d687aacc1781776
source_content_hash: 822da07e9b9e836178d96a5700880ff3304cc0361732086f9022254c2844ad41
generated_at: '2026-11-13T06:36:15+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: f3f2cd6702953d
source_anchor: A classifier reviews actions Claude is about to take, such as navigating
  to a new website
validation: schema, Chinese text, exact source anchor, source version
---

# Claude in Chrome 正式开放使用

文章宣布 Claude in Chrome 当时向全部付费套餐开放，可利用现有登录状态读取网页、填写表单并跨页面执行任务，安全分类器在动作执行前核对其是否符合用户请求。防护结合模型训练、工具结果探针与动作审核；官方在较强攻击评测中报告，完整防护下部分模型未出现成功攻击，Fable 5 的成功率为0.3%。

**阅读价值：**有助于理解浏览器代理的分层防护设计，以及企业通过允许域名和人工审批设置约束自动操作的方式。

**证据与限制：**评测中的零成功率不保证现实安全，攻击方式仍会演变；部分统计针对实际到达模型的攻击。当时仅支持 Chrome，本地文件及其他应用操作仍需桌面端。

[原文](https://claude.com/resources/articles/claude-in-chrome-generally-available)
