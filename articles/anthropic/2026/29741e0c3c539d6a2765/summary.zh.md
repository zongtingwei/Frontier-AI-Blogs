---
article_id: 29741e0c3c539d6a2765
source_content_hash: 5c7e12cae0c92c885a3a4b851a6346bfb84451eefdd8c242ce0496a4bad115dc
generated_at: '2026-11-13T06:14:37+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 90122f69468f53
source_anchor: in channels and with connectors that never touch protected health information
  (PHI).
validation: schema, Chinese text, exact source anchor, source version
---

# 医疗机构如何使用 Claude Tag

文章介绍三家医疗科技企业在不涉及受保护健康信息（PHI）的 Slack 工作流中使用 Claude Tag：Insight Health 协同另一智能体调查告警并提出修复，Tennr 维护招聘工具，Medallion 汇集支付方规则知识。团队通过频道授权、连接器权限和专家复核划定边界；涉及生产数据时，另一受 BAA 覆盖的智能体先屏蔽 PHI。案例报告关键告警关闭和内部工具迭代有所提速，但代码合并与规则监督仍按各自流程管理。

**阅读价值：**提供医疗机构在非临床工作中配置智能体权限的具体参考，尤其适合比较分频道授权、敏感数据隔离、公开协作记录和专家纠错机制。

**证据与限制：**Claude Tag 当时处于测试版且不受 Anthropic BAA 覆盖，案例不能外推至直接处理 PHI。97% 告警无需工程师介入关闭是企业自报，并不表示修复代码可免审合并，也不构成临床效果证据。

[原文](https://claude.com/resources/articles/how-healthcare-organizations-use-claude-tag)
