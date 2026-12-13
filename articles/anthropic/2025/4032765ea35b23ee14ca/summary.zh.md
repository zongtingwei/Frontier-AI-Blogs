---
article_id: 4032765ea35b23ee14ca
source_content_hash: 6fd4be660970ed6e5ed43414ec50a56cfae18427db02dbd1d996d52ba5245d37
generated_at: '2026-12-13T12:37:00+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 6fd4be660970ed6e5ed4
source_anchor: poisoning attacks require a near-constant number of documents regardless
  of model and training data size
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:37:00+00:00'
  source_content_hash: 6fd4be660970ed6e5ed43414ec50a56cfae18427db02dbd1d996d52ba5245d37
  reading_scope: full_text
---

# 少量样本即可污染任意规模LLM：Anthropic等机构大规模投毒实验

Anthropic对齐科学团队与UK AISI、The Alan Turing Institute合作，训练600M至13B参数的72个模型，测试以<SUDO>为触发词的拒绝服务后门攻击。结果显示，无论模型规模和训练数据量如何，注入约250篇恶意文档（约42万token）即可成功植入后门，攻击成功取决于投毒文档的绝对数量而非占比；100篇不足以稳定奏效。

**阅读价值：**可用于了解LLM预训练数据投毒的可行规模与实验设计，包括以困惑度差距衡量后门效果、控制投毒文档数量与训练数据量的实验方法，为安全防御和数据审查研究提供参考。

**证据与限制：**结论基于特定实验设置：触发低风险行为的拒绝服务后门，模型最大仅13B参数。该规律是否适用于更大模型、代码后门或绕过安全护栏等更复杂行为尚不明确，博客亦指出这些行为在以往研究中更难实现。

[原文](https://www.anthropic.com/research/small-samples-poison)
