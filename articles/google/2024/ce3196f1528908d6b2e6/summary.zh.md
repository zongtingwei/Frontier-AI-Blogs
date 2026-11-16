---
article_id: ce3196f1528908d6b2e6
source_content_hash: 432a5bf1d3f3e50e8f41f4c1c2f8776190d8b2395747d8decab1eea73ec4ec1d
generated_at: '2026-11-16T15:43:26+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 432a5bf1d3f3e50e8f41
source_anchor: a qualitative analysis of approximately 200 observed incidents of misuse
  reported between
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:43:26+00:00'
  source_content_hash: 432a5bf1d3f3e50e8f41f4c1c2f8776190d8b2395747d8decab1eea73ec4ec1d
  reading_scope: full_text
---

# 报告：基于真实案例的生成式 AI 滥用战术分类

报告由 Google DeepMind、Jigsaw 与 Google.org 的研究人员撰写，基于 2023 年 1 月至 2024 年 3 月间约 200 起媒体报道的滥用事件（去重后 191 起）的定性分析，结合既有文献，构建生成式 AI（GenAI）滥用战术分类。分类区分两大类：利用 GenAI 能力的 10 种战术（如 Impersonation、Sockpuppeting、Appropriated Likeness、NCII、CSAM、Falsification、Counterfeit、IP Infringement、Scaling & Amplification、Targeting/Personalisation），以及攻击 GenAI 系统本身的 8 种战术（如 Prompt Injection、Jailbreaking、Poisoning、Model Extraction 等）。主要发现：约九成案例属于利用系统能力而非直接攻击系统；最常见战术是操纵人物形象与伪造证据；首要目标是操纵舆论（27%），其后为牟利（21%）与诈骗（18%）；大多数滥用并不需要高技术门槛，只需利用易获取的生成能力。报告还归纳了按目标组织的滥用策略（如虚假信息、内容农场、名人诈骗广告、数字复活等），并提出预 inoculation（prebunking）等非技术干预建议。

**阅读价值：**可用于信任与安全团队、政策制定者和研究者了解现实中 GenAI 滥用的具体战术、动机与组合策略，指导安全评测、对抗测试和针对性缓解设计；附录提供目标与策略的完整清单，便于直接引用分类框架。

**证据与限制：**数据完全来自媒体报道，存在报道偏差：隐蔽攻击和低可见度伤害可能被低估；分析仅覆盖 2023 年 1 月至 2024 年 3 月，是时间点快照而非纵向结论；动机推断依赖报道上下文，非确定性；绝大多数案例涉及文本提示模型而非真正多模态使用；针对系统的真实攻击仅记录两例，实际数量可能更高。

[原文](https://arxiv.org/pdf/2406.13843)
