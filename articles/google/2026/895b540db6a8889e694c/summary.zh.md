---
article_id: 895b540db6a8889e694c
source_content_hash: 5a191b46a48c49488bd32a4cff0ca68517e6c2a21e06986f5cc52c648b5b200d
generated_at: '2026-11-24T06:03:42+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 5a191b46a48c49488bd3
source_anchor: we used teams of Gemini 4 agents to improve well-known quantum algorithms
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:03:40+00:00'
  source_content_hash: 5a191b46a48c49488bd32a4cff0ca68517e6c2a21e06986f5cc52c648b5b200d
  reading_scope: full_text
---

# Gemini 4 智能体团队结合 Lean 形式化验证改进量子算法

博客介绍 Google DeepMind 与 Google Quantum AI 用多个独立 Gemini 4 智能体团队搜索量子算法改进，所有结果用 Lean 定理证明器形式化验证，每四小时各团队通过虚拟会议交换与比较想法。报告中给出的成果包括：惯性约束聚变相关计算成本降低11.8倍、内存从5,650降至4,338个纠错量子比特；光敏分子量子模拟成本降低8倍；Cytochrome P450 酶模拟改进2.5倍、内存从481降至333量子比特；Grover 算法特定实现提速2.57倍、arcsin 例程提速290倍。相关 Lean 库、问题规范和已验证解法已在 GitHub 开源。

**阅读价值：**可了解用多智能体协作加形式化验证自动搜索量子电路优化的具体流程与量化结果；开源 Lean 库可直接用于量子算法的形式化建模与验证。

**证据与限制：**所有改进均经 Lean 数学证明而非在量子硬件上实测；博客官方报告指出这些算法所需资源仍超出首批纠错量子计算机的能力，改进属于算法资源估算层面，尚未在真实科学模拟中落地。

[原文](https://deepmind.google/blog/finding-faster-quantum-algorithms-with-agents-and-formal-verification)
