---
article_id: 175f05b6e283a13cdb74
source_content_hash: 5e5a2458df6def735a03ac8003010e90ec7e0e9dc7d95e25a81af72bd419bae7
generated_at: '2026-11-13T07:28:24+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 384e15a485e2cb
source_anchor: After enriching the context, we run multiple passes to ensure the comments
  are accurate
validation: schema, Chinese text, exact source anchor, source version
---

# CodeRabbit 利用 OpenAI 模型提升代码审查准确性

文章介绍 CodeRabbit 的多阶段代码审查流程：在沙箱中克隆仓库，结合历史、静态检查、代码图和工单补充差异上下文，再使用多个模型递归审查。o3 与 o4-mini 负责复杂缺陷及跨文件问题，GPT‑4.1 负责摘要、文档字符串和常规检查。公司报告采用 o3 后准确建议增加50%，客户报告 PR 周期缩短25%至50%、生产缺陷减少50%。

**阅读价值：**为代码审查产品提供具体实现参考：先补足仓库与团队上下文，再按任务复杂度分配模型，并用多轮检查降低无效评论。

**证据与限制：**准确率、缺陷和效率改善来自企业及客户自报，正文未给出样本、对照或统计方法；开头的交付速度提升4倍与后文 PR 周期数据也未统一口径。

[原文](https://openai.com/index/coderabbit)
