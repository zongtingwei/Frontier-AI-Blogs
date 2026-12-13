---
article_id: bb6ac706c8cdd78f80c8
source_content_hash: daf0b8db217e2c06011d41ae318cf9d64333c71877cffd50ee3d29715b021f6e
generated_at: '2026-12-13T12:37:54+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: daf0b8db217e2c06011d
source_anchor: the jailbreak success rate was reduced to 4.4%, meaning that over 95%
  of jailbreak attempts were refused
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:37:54+00:00'
  source_content_hash: daf0b8db217e2c06011d41ae318cf9d64333c71877cffd50ee3d29715b021f6e
  reading_scope: full_text
---

# Constitutional Classifiers：抵御通用越狱攻击的防护系统

Anthropic介绍基于宪法原则训练的输入输出分类器，用合成数据过滤越狱提示。自动化评测中，无防护的Claude 3.5 Sonnet面对10,000条合成越狱提示成功率为86%，加防护后降至4.4%，过度拒答仅增加0.38%（统计不显著），计算开销增加23.7%。真人红队测试中183名参与者在两个月内投入超3,000小时未发现通用越狱；2025年2月公开演示中339名参与者在30万余次对话后，有1人找到通用越狱，4人通过全部八关。

**阅读价值：**了解基于宪法训练的分类器防越狱方法的设计思路、实测数据与已暴露的攻击手法（密码编码、角色扮演、关键词替换、提示注入），可用于设计LLM安全防护与红队评估方案。

**证据与限制：**评测结果基于特定版本的Claude模型和自选的越狱提示集；演示环境与真实攻击场景有差异（自动评分器提供更紧的反馈循环、未实施实时防护更新）；官方亦承认该系统不能阻止所有越狱，需配合其他防御手段。

[原文](https://www.anthropic.com/research/constitutional-classifiers)
