---
article_id: 41ce725530adfaa57d3e
source_content_hash: 773381294a01376c8861fbbc6ef1f7fb29cbdaf3a4f144b5604311ce73a72dec
generated_at: '2026-12-13T12:36:22+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 773381294a01376c8861
source_anchor: a refusal rate of 0.05% on harmless queries
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:36:22+00:00'
  source_content_hash: 773381294a01376c8861fbbc6ef1f7fb29cbdaf3a4f144b5604311ce73a72dec
  reading_scope: full_text
---

# Constitutional Classifiers++：更高效的通用越狱防护

博客介绍 Anthropic 的新一代 Constitutional Classifiers++，采用级联架构：低成本线性探针筛查模型内部激活，可疑对话升级至同时检查输入与输出的交换分类器集合。在 Claude Sonnet 4.5 流量一个月部署中，无害查询拒答率降至 0.05%，较第一代下降 87%；在约 198,000 次累计 1,700 余小时的红队测试中仅发现一个高风险漏洞，且尚无通用越狱被发现。应用于 Claude Opus 4.0 流量约增加 1% 计算开销。

**阅读价值：**了解用内部激活探针加级联分类器降低越狱防护成本与误拒率的具体工程方案，可用于设计对话安全过滤系统或评估类似防护的取舍。

**证据与限制：**数据来自 Anthropic 自报的红队测试与部署统计，针对 CBRN 类有害内容；博客指出模型在部分越狱下 GPQA Diamond 成绩可从 74% 降至 32%，且未发现通用越狱不等于不存在，防护效果随攻击演化可能变化。

[原文](https://www.anthropic.com/research/next-generation-constitutional-classifiers)
