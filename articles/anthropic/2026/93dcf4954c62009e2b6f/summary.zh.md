---
article_id: 93dcf4954c62009e2b6f
source_content_hash: b1a044a28eaadf7ee31281f77988a37b90718675bcf4131982e85b596ce2040d
generated_at: '2026-11-13T15:01:03+00:00'
language: zh-CN
method: api_reading
generator: k3.1-pro-highspeed
batch_id: b1a044a28eaadf7ee312
source_anchor: Working from it, and without human input into any design decision,
  Claude Opus 4.8
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T15:01:03+00:00'
  source_content_hash: b1a044a28eaadf7ee31281f77988a37b90718675bcf4131982e85b596ce2040d
---

# Claude自主完成从头蛋白质结合物设计的技术报告

报告让Claude Opus 4.8和Mythos Preview依据约1.6万词的固定协议提示，在无人介入具体设计决策的条件下，用开源结构生成、序列设计和共折叠预测工具开展24至48小时任务，自主研究靶点、选择表位、安装运行软件、优化候选并提交每靶点30个排序设计；人类仅选定靶点、提供限时云GPU预算、订购合成并解释数据。两家独立CRO以不同表达与SPR格式测量结合并盲法整合标签，成熟GDF-8因聚集被排除后，15个靶点的1,320个设计中有354个结合，命中率26.8%，14个靶点获得结合物，各任务排名第一设计的合并命中率为49%；194个结合物的KD低于100 nM，90个低于10 nM。RBX1上90个设计有28个结合，同板复测中最佳设计为3.9 nM、竞赛获胜条目为45 nM；单靶点Mythos Preview命中率为35.1%，高于其多靶点任务的26.7%，但单靶点同时获得更多每靶点算力，不能据此分离专注度、预算或模型因素。

**阅读价值：**可用于评估AI代理能否端到端组织蛋白质设计流程，并为实验室复现协议、比较候选筛选与排序方法提供公开提示词、设计来源记录、共折叠预测和两家CRO的原始结合数据；发布材料覆盖全部1,440个设计及1,320个可靠测量设计。

**证据与限制：**证据仅限体外结合，未测定任何设计或复合物的实验结构，也未测试活性、功能或疗效，所有结合姿态均为预测；五个寡聚靶点的亲和力受多价效应影响，只是表观值。多数模型、任务格式与靶点组合仅运行一次，运行波动和模型差异混杂，竞赛对照也不是受控基准且部分竞赛资料在设计语料中；MBP为0/90、BBF-14仅3/90，共折叠高分未能预先识别这些失败。

[原文](https://www-cdn.anthropic.com/30bf50e22a01388bb29bf077ee3f244531594b7a.pdf)
