---
article_id: 4032765ea35b23ee14ca
source_content_hash: 27ac943adf3f1500f3b7de126b4b8a8c6866ba6247a842cda824696f29f83e20
generated_at: '2026-11-13T07:19:53+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: c0cf0cbf13e556
source_anchor: 100 poisoned documents were not enough to robustly backdoor any model
validation: schema, Chinese text, exact source anchor, source version
---

# 少量样本即可毒化不同规模的大语言模型

Anthropic与合作机构在600M至13B参数模型上研究预训练数据投毒，通过固定触发词诱导模型输出乱码，并比较不同干净数据量与恶意文档数量的影响。研究共训练72个模型，报告在该设置下250篇恶意文档即可植入后门，100篇不足以稳定成功；结果提示投毒效果更取决于恶意样本绝对数量，而非其在训练集中的比例。

**阅读价值：**提示安全研究与数据治理需要关注少量恶意样本，不能仅凭训练语料规模扩大或污染占比下降判断风险减轻。

**证据与限制：**证据限于最高13B参数模型及简单乱码后门，使用输出困惑度衡量效果；尚不清楚能否推广到更大模型、复杂有害行为或经过后训练的系统。

[原文](https://www.anthropic.com/research/small-samples-poison)
