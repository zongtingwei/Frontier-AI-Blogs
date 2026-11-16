---
article_id: 5eaa11a7d62861381fff
source_content_hash: faadb954b565545bd8ecbec439aa0de8abe4f220c8bc7f1cfbeeb9302b705ea7
generated_at: '2026-11-16T12:47:33+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: faadb954b565545bd8ec
source_anchor: three independent shards of the full system in different datacenters
  spread over four countries and two continents
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:47:33+00:00'
  source_content_hash: faadb954b565545bd8ecbec439aa0de8abe4f220c8bc7f1cfbeeb9302b705ea7
  reading_scope: full_text
---

# 英国慈善机构Comic Relief如何在七小时内处理数百万英镑捐款

博客介绍2017年红鼻子日（Red Nose Day）期间，Comic Relief借助Google Cloud技术伙伴Pivotal，在GCP上运行Pivotal Cloud Foundry托管捐款处理系统。活动当时预期峰值每秒300笔捐款、约100万笔捐款总量和10万并发网页会话，最终该活动筹款超过7,300万英镑。架构上采用无状态微服务，在四个国家、两大洲的不同数据中心部署三个独立分片，通过DNS分流，并以最终一致性设计保证多重故障下仍能接受捐款。

**阅读价值：**提供了一个具体的高并发慈善捐款系统案例，可参考其多分片冗余、最终一致性和多云部署（五年间在私有数据中心和三个公有云上运行且不改代码）的架构实践，以及Pivotal Cloud Foundry在GCP上的部署经验。

**证据与限制：**数据与架构描述来自Pivotal工程负责人访谈及厂商自述，筹款金额为活动后统计；文中性能表现属经验分享，非独立评测。

[原文](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/how-british-charity-comic-relief-processed-millions-uk-pounds-seven-hours-red-nose-day)
