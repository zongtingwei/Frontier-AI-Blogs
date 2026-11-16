---
article_id: be87295df74ed2b2bbf2
source_content_hash: 2477955ef57bf8d2e54e2f1ed3d37e821456959b864c6e456cf1cf568b5354c2
generated_at: '2026-11-16T15:42:40+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 2477955ef57bf8d2e54e
source_anchor: 'Threat modelling: Taking inspiration from cybersecurity, we adopt
  a conservative, worst-case'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:42:40+00:00'
  source_content_hash: 2477955ef57bf8d2e54e2f1ed3d37e821456959b864c6e456cf1cf568b5354c2
  reading_scope: full_text
---

# Google DeepMind AI Control 路线图报告（v0.1）解读

报告（v0.1，2026年）提出 Google DeepMind 应对内部部署 AI 智能体可能失准（misalignment）的 AI control 方案：借鉴网络安全“内部威胁防护”思路，采用保守的最坏情况威胁建模，假设不可信模型具有协调一致的对抗目标。报告引入 TRAIT&R 分类法（基于 MITRE ATT&CK），将威胁分为失控、工作破坏、直接伤害三类，并提出两条防御不变量：可靠检测失准意图或行为、有效阻止与响应攻击。核心是能力-缓解阶梯：检测设 D1–D4 四级（从 CoT 监控到行为/不可信监控、内部激活监控），预防与响应设 R1–R3 三级（从异步告警到同步监控、访问控制、关停基础设施），共建议 15 项具体分层缓解措施，并给出覆盖率和响应时限等量化目标（如 R2 阶段覆盖率 >99%、响应 <24h）。

**阅读价值：**可作为 AI 安全研究者与安全工程团队设计内部智能体防护体系的参考框架：理解如何把威胁建模、检测/响应不变量和随模型能力升级的缓解措施组织成可操作的分层方案，也提供了红队测试、监控召回率评估等保障方法的思路。

**证据与限制：**报告明确说明威胁建模基于理论推演而非实证数据，TRAIT&R 可能不完整或不准确；缓解措施与能力等级的对应关系存在不确定性，R3 级建议更具推测性；攻击执行能力的评测方法仍是开放问题；报告自认 AI control 是新兴领域，路线图会随经验积累演进，且对超强智能 AI 预期不可行。全部为 Google DeepMind 的规划性内容，非已验证的实验结果。

[原文](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/securing-the-future-of-ai-agents/gdm-ai-control-roadmap.pdf)
