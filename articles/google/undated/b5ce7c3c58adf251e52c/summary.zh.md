---
article_id: b5ce7c3c58adf251e52c
source_content_hash: ab362855a8ede887607b430d1ff9832b5f68f6856ac8d86d443dd46b37d8f57a
generated_at: '2026-11-16T15:47:57+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ab362855a8ede887607b
source_anchor: 'We identify four areas of risk: misuse, misalignment, mistakes, and
  structural risks'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:47:57+00:00'
  source_content_hash: ab362855a8ede887607b430d1ff9832b5f68f6856ac8d86d443dd46b37d8f57a
  reading_scope: full_text
---

# Google DeepMind《AGI 技术安全与安保方法》技术报告

报告介绍 Google DeepMind 针对 AGI 严重风险的技术方法，将风险分为滥用（misuse）、错位（misalignment）、错误（mistakes）和结构性风险四类，并聚焦前两者的技术缓解。针对滥用，策略是阻止恶意行为者获取危险能力，包括通过危险能力评估与威胁建模设定能力阈值，再叠加安全后训练、越狱抵抗、能力抑制、监控、访问限制及模型权重安全防护（如硬件 enclaves 加密处理），并以红队压力测试和 inability/control 两类安全案例提供保障。针对错位，报告提出两道防线：模型层面通过放大监督（如 AI 辩论）、引导模型行为与鲁棒训练训练对齐模型；系统层面借鉴计算机安全，将模型视为不可信内部人员，采用监控、沙箱和最小权限访问控制。报告还讨论不确定性估计、可解释性和更安全设计模式等使能方向，并基于五项核心假设（如当前范式延续、无人类能力上限、约 2030 年前可能开发出能力匹配或超过第 99 百分位熟练成年人的 Exceptional AGI（Level 4）、能力近似连续性）论证方法的合理性。

**阅读价值：**了解一家前沿 AI 实验室对 AGI 严重风险的技术缓解路线图：包括危险能力评估与阈值设定、纵深防御式的滥用与错位缓解设计、安全案例（inability、control 等）的构建思路，以及可解释性、不确定性估计等研究方向的优先级判断，可为 AI 安全研究、评估体系设计和治理讨论提供参考框架。

**证据与限制：**报告自称是研究议程而非解决方案，许多技术尚不成熟（如可解释性仍处于早期、能力抑制/unlearning 效果存有争议）。方法仅覆盖可预见能力范围内的风险，明确将结构性风险、错误类风险、治理问题和超级智能相关风险置于范围之外；依赖当前范式延续和近似连续性等假设，若范式转变或出现能力跃迁，整套方法需要重新评估。文中对 AI 时间线和加速增长的讨论属于预测性分析，非实证结论。

[原文](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/evaluating-potential-cybersecurity-threats-of-advanced-ai/An_Approach_to_Technical_AGI_Safety_Apr_2025.pdf)
