---
article_id: 4cb29aa98543843dbe81
source_content_hash: 82d07406c2b3694d83344643a14217b3110b1456a9d51989ab79b3ee33460cc0
generated_at: '2026-11-16T11:09:40+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 82d07406c2b3694d8334
source_anchor: eliminating the need for manual model training and replacing it with
  administrator-defined instructions
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:09:40+00:00'
  source_content_hash: 82d07406c2b3694d83344643a14217b3110b1456a9d51989ab79b3ee33460cc0
  reading_scope: full_text
---

# Google Drive 基于 Gemini 的数据分类开放 beta

博客宣布 Drive 的 Gemini 驱动 AI 分类进入开放 beta。此前 AI 分类需管理员人工标注训练文件，现在改为管理员用自然语言指令让 Gemini 模型解释指令、评估文件并应用数据分类标签，免除人工训练。该功能支持大规模执行 DLP 策略、保留规则和审计中的标签元数据，并防止代理工作流自主访问敏感数据。管理员可选择标签、给出指令、限定评估范围；有权限的文件编辑者和所有者可复核、接受或修改自动标签，审计日志记录标注及用户操作。

**阅读价值：**帮助企业管理员了解如何用指令替代人工训练完成大规模文件分类，配置入口位于管理控制台 Security > Access and data control > Data classification，并可通过控制台查看标签应用指标。

**证据与限制：**属于开放 beta，分批推出目标2026年9月30日前完成；仅面向 Enterprise Plus、Google AI Pro for Education 与 Frontline Plus 等支持许可版本；最终用户无单独设置。

[原文](https://workspaceupdates.googleblog.com/2026/08/gemini-based-data-classification-in-Google-Drive-is-now-available-in-open-beta.html)
