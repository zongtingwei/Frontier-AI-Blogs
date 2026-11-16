---
article_id: 527d12684a34af5d5cf4
source_content_hash: 31034a71dc2be0a6c350a271a1efbcf9071faf9027e8828e88c09dc5be91ab6c
generated_at: '2026-11-16T15:42:19+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 31034a71dc2be0a6c350
source_anchor: ERA generated methodologically diverse models for influenza, COVID-19,
  and respiratory syncytial virus (RSV)
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:42:19+00:00'
  source_content_hash: 31034a71dc2be0a6c350a271a1efbcf9071faf9027e8828e88c09dc5be91ab6c
  reading_scope: full_text
---

# ERA：基于LLM树搜索的自主多病原体疾病预测技术报告

报告介绍ERA系统，用LLM引导的蒙特卡洛树搜索（基于PUCT）迭代生成、执行和优化可执行的Python预测模型，应用于CDC三个预测中心任务：对50个州、华盛顿特区和波多黎各共52个辖区、0–3周区间、23个分位数的每周住院人数进行概率预测。搜索以WIS为优化指标，按验证+2×回溯测试的选择分数选节点；2025–26呼吸道季节前用90个提示种子运行142次树搜索（每个最多2500节点），生成逾207,500个候选模型，选出54个公开于GoogleHub，其中19个构成三个Google-SAI集成实时提交。前瞻性结果显示：流感集成在43个合格提交中排名第一（相对log WIS 0.91），新冠集成在11个合格提交中排名第一（0.96），RSV集成在4个合格提交中排名第一（0.89），均优于对应CDC中心集成，流感集成被CDC评为该季最佳模型。回溯实验表明优化指标影响预测行为（CRPS最稳定），更高层级Gemini模型改善预测分数；指令遵循保真度因方法而异，NU-PGF_FLUH在所有配置下均未完全匹配。局限包括系统性低估疫情上升期、梯度提升实现偏好、简单等权集成、各模型任务集合不完全一致，以及搜索过程随机性（但生成的代码本身确定、可审计、开源）。

**阅读价值：**了解如何用LLM驱动的树搜索自动化生成方法多样的流行病学预测模型并构建竞争性集成；报告给出完整的提示模板、评分函数（WIS/log WIS/CRPS/Log Score）、两阶段节点选择方案和回溯实验设计，可用于复现或借鉴自动化科学建模流水线。模型代码、提示与每周提交均在GoogleHub开源（Apache 2.0）。

**证据与限制：**结果基于2025–26美国呼吸道季节的州/领地级住院预测，未覆盖全国目标；模型加入时间和任务覆盖不同使严格对等比较不可行（仅以80%覆盖阈值缓解）。前瞻性能为竞赛排行榜比较，不构成临床或决策效果验证。指令保真与优化指标实验为小规模探索性回溯分析；主要组件多由Gemini 2.5 Flash生成（计划2026年10月弃用），搜索算力为2025年秋季快照，未来所需搜索预算可能小得多。

[原文](https://arxiv.org/pdf/2605.16238)
