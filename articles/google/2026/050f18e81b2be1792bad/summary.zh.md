---
article_id: 050f18e81b2be1792bad
source_content_hash: 1204514668489628d0505ad2f72ea71465dd5d7245583a99af953eb32d8c641e
generated_at: '2026-12-23T01:54:41+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 1204514668489628d050
source_anchor: a stateful neuro-symbolic runtime monitor designed to mediate
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:54:41+00:00'
  source_content_hash: 1204514668489628d0505ad2f72ea71465dd5d7245583a99af953eb32d8c641e
  reading_scope: full_text
---

# Google DeepMind 报告：面向自主编码代理的有状态神经符号安全监督代理（Security Oversight Agent）

报告介绍 Google DeepMind 的 security oversight agent，一个部署在编码代理工具执行边界的神经符号运行时监控器。架构上，内存确定性规则与实时环境检查（Safe Browsing、deps.dev、本地文件校验等）优先处理常规调用（<1 ms 中位延迟），仅将未解决的语义问题升级为三类有界 LLM 检查（LLM 辅助规则、基于证据的 LLM 判官、只读代理裁决器）；会话级 Security State 以 Temporal Knowledge Graph 在模型上下文之外追踪跨轮污染（taint）传播、用户意图与先前拒绝，能在上下文压缩后保留证据，裁决按 strictest-wins（DENY > ASK > ERROR > ALLOW）聚合并默认 fail-closed。评测方面：七天内生产流量检查超3000万次工具调用，65.5% 无 LLM 结算，标记1.43%，平均推理成本每次调用 $0.0014；1万良性会话回放通过率98.8%；自适应注入 ASR@10 从18.2%降至10.2%；Gray Swan IPI Black 上 Gemini 3.8 Flash 三波平均 ASR 从1.287%降至0.445%；MonitoringBench 拦截99.8%（423/424）攻击轨迹；直接红队归一化 ASR 19.2%（跨会话攻击下达80.0%）。

**阅读价值：**为构建自主编码代理的运行时安全防护提供可落地的参考架构：报告详述了威胁矩阵分类、TKG 污染追踪、三层级联策略评估、用户意图账本与配置化 Product Manifest 的设计细节，以及生产延迟、成本与各类红队评测的具体数值，可用于设计或评估类似的工具调用监控与权限干预系统。

**证据与限制：**评测数据主要来自 Google 内部生产流量与离线回放，部分回放会话为合成构造；LLM 检查占34.5%的调用，其正确性是策略执行的前提，报告不提供对抗性鲁棒性的形式化保证；静态 shell 分析存在盲点，跨会话状态重置使归一化 ASR 达80.0%，单调污染模型在超长会话中会推高升级率；报告还声明不覆盖恶意用户直接越狱、隐蔽策划等对齐失效，且各指标均属自报结果。

[原文](https://deepmind.google/documents/63/SecurityOversightAgent.pdf)
