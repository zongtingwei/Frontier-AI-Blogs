---
article_id: 8eb9663ddef08f2654e5
source_content_hash: 15062ee3191adcd18139a79df7ce53cc86526468e7d29703bf413347f70868e2
generated_at: '2026-12-22T05:57:22+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 15062ee3191adcd18139
source_anchor: We found that we could not rule out the Biological or Cybersecurity
  CCLs for Gemini Helium.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T05:57:22+00:00'
  source_content_hash: 15062ee3191adcd18139a79df7ce53cc86526468e7d29703bf413347f70868e2
  reading_scope: full_text
---

# Gemini Helium 模型卡：架构、评测与前沿安全评估

报告是 Gemini Helium 的官方模型卡，发布于 2026 年 12 月。Helium 由 Gemini 4 Hydrogen 适配而来，定位为兼顾智能、速度与效率的模型，适用于高吞吐低延迟负载、并行子代理、多步代理式编程、知识工作与日常辅助。输入支持文本、图像、音频和视频，统一上下文窗口最高 1M token，默认同步输出 128K，可通过后台长解码达 1M；通过 Gemini 应用、Gemini API、Google AI Studio、Google Antigravity、Search AI Mode 及部分 Workspace 功能等渠道分发。评测覆盖通用能力、代理式编程、知识工作、多模态理解、长上下文及科学与推理，结果表为 2026 年 12 月快照。训练与开发安全评测中，图文安全较 Hydrogen 提升 3.50pp，文本安全持平，多语言安全 -0.40pp，不当拒答减少 6.00pp，但语气评分 -2.00pp。前沿安全方面：相对 Gemini Argon 的 MCC 评估显示通用能力有提升但低于 MCC 阈值，未触发完整关键能力评测；由于无法排除 Argon 达到生物和网络安全 CCL，报告对 Helium 做了针对性评估，结论是无法排除其 Biological 与 Cybersecurity CCL，CBRN 化学/辐射/核 TCL、有害操纵 CCL 及 ML R&D 相关 CCL 未达到，而失控域的隐匿与情境感知 TCL 未作出排除判定。缓解措施包括预训练数据过滤、监督微调与强化学习对齐、产品级与系统级安全过滤、使用监控，并针对 CBRN 与网络安全滥用强化了防护。

**阅读价值：**帮助开发者与企业在选型和部署前了解 Helium 的输入输出规格、适用场景、分发渠道及官方自报的安全评测差距；其前沿安全评估章节可作为理解模型能力阈值评估流程（MCC、CCL/TCL）的实例参考。

**证据与限制：**报告为 Google DeepMind 自述文档，架构、训练数据与硬件细节均指向 Gemini Hydrogen 模型卡，本卡未给出独立信息；能力评测结果表在文本中未含具体数值，且厂商自报评测不等于第三方验证；CCL/TCL 结论多为'无法排除'而非否定性判定；知识截止为 2026 年 3 月，部分领域可能更旧；模型可能幻觉、偶发超时，并在高思考级别消耗更多 token。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-Helium-Model-Card.pdf)
