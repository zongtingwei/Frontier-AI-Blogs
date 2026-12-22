---
article_id: e7232d52f37fd859a2ad
source_content_hash: adb0c1dff49ceddcec87848171bf72513d9c12b07fd5f70cadeb6d87cf155623
generated_at: '2026-12-22T07:17:13+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: adb0c1dff49ceddcec87
source_anchor: Claude Fable 5.1 and Claude Mythos 5.1 are the same model, but with
  different levels of safeguards
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T07:17:12+00:00'
  source_content_hash: adb0c1dff49ceddcec87848171bf72513d9c12b07fd5f70cadeb6d87cf155623
  reading_scope: full_text
---

# Claude Fable 5.1 与 Mythos 5.1 发布：编码与科研能力提升、降价及安全机制更新

博客介绍 Anthropic 发布 Claude Fable 5.1 和 Mythos 5.1（同一模型、不同防护级别）。Fable 5.1 通过降低缓存读取价格（75% 折扣，$0.25/百万 token），典型工作负载成本约降 25%，高智能体任务最高约降 45%；在 Terminal-Bench-Science 0.1 得 52.6%、Terminal-Bench 4.0 得 55.8%、CursorBench 3.2.0 得 73.4%。科研方面，Mythos 5.1 在 12 个蛋白靶点上设计出高亲和力结合剂（命中率近 50%），Fable 5.1 生成金星高分辨率高程图、将七个开源模型 GPU 推理提速至多 2.5 倍并经外部湿实验验证。同时介绍 EFS 企业隐私方案、更精准的生物与网络安全防护、防蒸馏机制及 EU AI Act 水印合规。

**阅读价值：**可用于了解该版本模型在编码、知识工作与科研任务上的具体基准表现、缓存定价带来的成本变化，以及企业数据隐私（EFS）、可信访问计划（CVP、LSVP）和水印检测 API 的适用对象与申请方式。

**证据与限制：**性能数字与成本节省为 Anthropic 官方或合作方自报评测结果，部分为早期合作伙伴定性反馈；Mythos 5.1 仅向经审核的美国组织开放；蛋白结合剂结果仅限 12 个靶点的外部验证，GPU 提速为估算成本节约；对齐评估在长上下文、多智能体等场景覆盖有限。

[原文](https://www.anthropic.com/claude-fable-and-mythos-5-1)
