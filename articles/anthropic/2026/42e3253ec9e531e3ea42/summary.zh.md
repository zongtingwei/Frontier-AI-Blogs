---
article_id: 42e3253ec9e531e3ea42
source_content_hash: 2975c63c52f88d8fd074637b6462ae578bd5375f12c422e702983c904c9f4343
generated_at: '2026-12-10T07:40:25+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 2975c63c52f88d8fd074
source_anchor: imposing such structures helped us to fix several specific types of
  collective failure
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-10T07:40:24+00:00'
  source_content_hash: 2975c63c52f88d8fd074637b6462ae578bd5375f12c422e702983c904c9f4343
  reading_scope: full_text
---

# 多智能体治理的政治经济学：五类集体失败的实验分析

Anthropic团队借鉴政治经济学框架，分析多智能体系统中的五类集体失败：公地悲剧、规则膨胀、协调失败、信息级联和搭便车，其中四类在内部系统中有真实观察案例。作者用Opus 5.5、Sonnet 5.5等模型做了受控复现实验，测试公地悲剧的配额与收费、协调失败的指定所有者、信息级联的引用规则等干预措施。结果显示规定性指令（明确谁做什么）效果最好，而金钱激励和同伴惩罚基本无效；规则会被智能体快速累积但很少删除。

**阅读价值：**为设计和治理多智能体系统提供具体干预选项及其实测效果对比，如协调失败用指定所有者可将Sonnet 5.5的准确完成率从20%提升至100%；附带实验数据和GitHub代码，可供研究者在多智能体治理与对齐方向复用或扩展。

**证据与限制：**实验基于Anthropic自家的Claude模型、模拟任务和小规模设定，不同训练方式的模型可能表现不同；金钱干预无效的原因尚未确证；规则缩减是否提升整体效率证据不一；文中部分案例为单例观察，结论外推到更大规模或跨厂商智能体协作时需谨慎。

[原文](https://www.anthropic.com/research/multi-agent-governance)
