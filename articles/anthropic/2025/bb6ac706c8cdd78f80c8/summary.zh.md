---
article_id: bb6ac706c8cdd78f80c8
source_content_hash: ec9c27dcc039d49ec9ad0e21b728de06ef3692442cf7637a71feb134a9145588
generated_at: '2026-11-13T08:29:47+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 3c56519dc39f5c
source_anchor: the jailbreak success rate was reduced to 4.4%, meaning that over 95%
  of jailbreak attempts were refused.
validation: schema, Chinese text, exact source anchor, source version
---

# 宪法分类器：防御通用越狱攻击

Anthropic 介绍用内容规则生成合成数据，训练输入与输出分类器以拦截越狱攻击；在一万条合成攻击评测中，受保护模型的攻击成功率由86%降至4.4%，计算成本增加23.7%。早期原型红队测试未发现满足十题标准的通用越狱，但后续公开演示有四名参与者通过八关，其中一人的方法被认定为通用越狱，表明防护仍有缺口。

**阅读价值：**为研究分层模型防护提供方法参考，并展示应分别评估攻击成功率、误拒、计算开销及公开红队发现。

**证据与限制：**原型红队、自动评测和公开演示的模型或测试条件不同，不能合并解释；公开演示聚焦化学武器问题，结果不证明能阻止所有攻击，自动评分也存在误差。

[原文](https://www.anthropic.com/research/constitutional-classifiers)
