---
article_id: 100c36cc6e13529abf2a
source_content_hash: 7cfae0d010cf0b9e398638e20b443631a4de4c7670cd8965f6b915c6307ac0c7
source_summary_hash: 7ca1bfc9622be686e44f61286e76baa5af61116f9ef4e0702f3e41392a088cc2
generated_at: '2026-12-04T02:21:48+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: These problems range from specialized open questions to well-known
  conjectures in their respective fields
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-04T02:22:51+00:00'
  input_hash: 60442833fb40ac5017685d4b9c7704d79dc989fad36296829365cd4a7ad20a90
---

# Tencent Hunyuan Hy4: Benchmarking Open-Source Models on 140 Unsolved Math Problems

Tencent Hunyuan built the HYM140 benchmark of 140 explicitly stated unsolved math problems spanning geometry, analysis, algebra, number theory, combinatorics, graph theory, and theoretical computer science, and used it to evaluate seven models including GPT-6.1 Sol, GPT-5.6 Sol, Hy4, Kimi K3.1 Pro, DeepSeek V4.1 Flash, Qwen4-Max, and GLM-5.4. Officially reported results include GPT-6.1 Sol at 59.3% pass@1 (about $1.55 per run) and Hy4 at 26.4%, claiming to solve 52 problems—among them a planar counterexample to the 1961 Hammer problem of whether directional point X-rays uniquely determine convex bodies, extended via the HyProver multi-agent system to arbitrary dimensions of α-chord functions, plus reported progress on advection-diffusion equation regularity, a reaction-diffusion level-set flattening conjecture, and StoqMA completeness for two-bit stoquastic graph Hamiltonians. The blog also reports hallucination rates per model and announces open-sourcing of Hy4 weights, full chain-of-thought traces for the 52 problems, and HyProver source code.

## Practical use

Useful for understanding how to benchmark models' mathematical research ability using unsolved open problems (avoiding benchmark contamination), for comparing accuracy-cost-hallucination data across models, and for seeing proof construction approaches in geometric tomography, PDE regularity, and Hamiltonian complexity. The released chain-of-thought traces and HyProver code allow reproduction and review.

## Evidence and limitations

Results are officially self-reported: proofs were graded by GPT-6 Astra (max) with human expert verification, and evaluation ran under Claude Code or Codex harnesses with differing inference budgets and cost accounting per model. The claimed solutions, counterexamples, and proofs have not undergone independent peer review; correctness should be judged by later academic scrutiny.

[Source](https://hunyuan.tencent.com/hymath)
