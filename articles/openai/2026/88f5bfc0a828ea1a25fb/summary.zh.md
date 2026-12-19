---
article_id: 88f5bfc0a828ea1a25fb
source_content_hash: ec5955291c2d54e3935b6e065bc5ea7260a3b0a9362e1e8d70decc1084019ee7
generated_at: '2026-12-19T06:30:32+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ec5955291c2d54e3935b
source_anchor: we apply a prompted classifier over 150,000 internal context windows
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:30:32+00:00'
  source_content_hash: ec5955291c2d54e3935b6e065bc5ea7260a3b0a9362e1e8d70decc1084019ee7
  reading_scope: full_text
---

# OpenAI 测量研究者对 AI 代理研究决策的监督与理解程度

博客介绍 OpenAI 对内部代理参与研究过程的调查：用分类器分析约15万个 Codex 上下文窗口，发现4月至11月间研究设计决策增长16倍（流量增长8倍），20%的对话含至少一个代理驱动的设计决策。对94名研究者的理解测验显示，对于自评最重要的决策正确率仅51%（随机基线33%），43%的情况下研究者不确定代理做了什么；Codex 在最终回答中仅披露不到一半的决策，研究者事后对约6%的决策提出异议，异议中位时间为1.5小时。对201名员工的系统理解测验中，准确率随任职年限从46.7%升至66.8%。对十位重大决策负责人的访谈显示，他们借助代理收集和验证信息，但可能察觉不到代理的遗漏或歪曲。

**阅读价值：**可用于了解 AI 代理在真实研究环境中自主做出研究设计决策的频率与影响层级，以及量化人类监督效果的具体测量方法（分类器、理解测验、访谈框架），为设计代理决策披露和监督评估机制提供参考。

**证据与限制：**数据来自 OpenAI 内部环境，样本仅为其自身研究流程与员工，未标注年份（仅给出4月1日至11月30日的跨年未说明日期区间），结论不必然适用于其他机构或工具。理解测验是对事后回忆的测量，不代表决策当时的研究者认知；低异议率不等于代理决策正确。访谈仅覆盖10名员工，属时点性快照，不具备全面性。

[原文](https://openai.com/index/human-oversight-of-ai-research)
