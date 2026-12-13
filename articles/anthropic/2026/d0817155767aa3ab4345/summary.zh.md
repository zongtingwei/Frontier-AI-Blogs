---
article_id: d0817155767aa3ab4345
source_content_hash: 12074d8a92bffdd4c7967462ac73e715501814ae2aa9cb1713a3cf76a60eaef9
generated_at: '2026-12-13T12:33:23+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 12074d8a92bffdd4c796
source_anchor: Across eight computational primitives—the basic routines that larger
  quantum algorithms are built from—for chemistry, optimization, quantum simulation,
  number theory, and numerical computing
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:33:23+00:00'
  source_content_hash: 12074d8a92bffdd4c7967462ac73e715501814ae2aa9cb1713a3cf76a60eaef9
  reading_scope: full_text
---

# 用 Claude 优化量子电路设计：可逆模逆元与 DQI 译码器提速

博客介绍 Anthropic 让 Claude Mythos 5 在闭环流程中（提出电路、由外部评估程序验证并按 qubit 数×门数打分）自主优化量子电路。在模逆元任务中，Claude 用 53 小时推导出无需存储分支历史的可逆 divsteps 实现，并用 Lean 证明与大规模数值模拟验证；相比之前最小设计，一组新电路多用 12% qubit 但减少 17 倍门数。对 DQI 的 Reed-Solomon 译码，Claude 改用 Berlekamp-Massey 方法并重构临时值，将门数较 Google 此前构造减少约 12 倍。

**阅读价值：**了解量子电路设计的可逆性与空间-时间权衡约束，以及 AI 在算法、电路架构和资源预算三个层面联合优化的具体做法与验证流程，可作为量子算法实现优化的方法参考。

**证据与限制：**结果来自外部评估程序验证、数值模拟与 Lean 形式化证明，属于理论设计与仿真层面，尚未在实际量子硬件上运行；博客自报的效率提升未经独立第三方复现；量子计算机本身仍处于数百到数千 qubit 的早期阶段，所述应用（如催化设计）依赖未来容错量子计算机。

[原文](https://www.anthropic.com/research/designing-efficient-quantum-circuits)
