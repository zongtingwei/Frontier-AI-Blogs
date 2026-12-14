---
article_id: a6ebb163a6c3bf175c39
source_content_hash: 4cff514d2c1790d77afe6a24fa005c0b9c4d0b56067b9dfdd061206dab01a7fa
generated_at: '2026-12-14T12:40:22+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 4cff514d2c1790d77afe
source_anchor: people make about 70% of the planning decisions but only 20% of the
  execution decisions
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-14T12:40:22+00:00'
  source_content_hash: 4cff514d2c1790d77afe6a24fa005c0b9c4d0b56067b9dfdd061206dab01a7fa
  reading_scope: full_text
---

# Anthropic关于Claude Code交互式智能体编程与专业知识回报的研究报告

Anthropic基于对约40万个Claude Code交互会话（约23.5万用户，2025年10月至2026年4月）的隐私保护分析，提出交互式智能体编程研究框架。结果显示典型会话中用户做约70%的规划决策、Claude做约80%的执行决策；用户领域专业知识越高，Claude每次指令完成的工作越多（专家会话每条提示触发约12次操作、3200词输出，新手约5次、600词）。七个月内调试类会话占比从33%降至19%，任务估计价值平均上升约27%，各主要职业的编程会话成功率达到软件工程师的相近水平。

**阅读价值：**了解智能体编程工具实际使用模式、人机分工与成功率的量化数据，可用于评估AI编程工具对不同职业知识工作者的影响，以及专业知识与编程背景在其中的相对作用；附有会话分类与成功判定的方法细节。

**证据与限制：**数据仅来自Claude Code用户，非交互式使用未纳入；成功判定基于转录文本分类器和git提交、测试通过等会话内证据，无法测量代码实际使用等真实世界结果；任务价值估计为粗略的自由职业市场对标，不宜当作实际美元金额；分类器大规模验证存在困难；结论为初步观察，相关性不能证明因果关系。

[原文](https://www.anthropic.com/research/claude-code-expertise)
