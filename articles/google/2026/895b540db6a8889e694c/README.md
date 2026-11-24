# Gemini 4 智能体团队结合 Lean 形式化验证改进量子算法

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-23

博客介绍 Google DeepMind 与 Google Quantum AI 用多个独立 Gemini 4 智能体团队搜索量子算法改进，所有结果用 Lean 定理证明器形式化验证，每四小时各团队通过虚拟会议交换与比较想法。报告中给出的成果包括：惯性约束聚变相关计算成本降低11.8倍、内存从5,650降至4,338个纠错量子比特；光敏分子量子模拟成本降低8倍；Cytochrome P450 酶模拟改进2.5倍、内存从481降至333量子比特；Grover 算法特定实现提速2.57倍、arcsin 例程提速290倍。相关 Lean 库、问题规范和已验证解法已在 GitHub 开源。

### 用途

可了解用多智能体协作加形式化验证自动搜索量子电路优化的具体流程与量化结果；开源 Lean 库可直接用于量子算法的形式化建模与验证。

### 证据与限制

所有改进均经 Lean 数学证明而非在量子硬件上实测；博客官方报告指出这些算法所需资源仍超出首批纠错量子计算机的能力，改进属于算法资源估算层面，尚未在真实科学模拟中落地。

[原文](https://deepmind.google/blog/finding-faster-quantum-algorithms-with-agents-and-formal-verification)
