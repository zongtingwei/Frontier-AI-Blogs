---
article_id: 0c723efc21d3921d5de1
source_content_hash: ad591b3beca7b545f2513d96ac559769b4b0254a9c38c6d1431bfccd98a82fbf
source_summary_hash: e7afa3b0da75bbd841c1014e0f64c09f3bdce33809c9648731b332208e6dabbf
generated_at: '2026-11-19T05:33:06+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we introduce CL-bench Life, a fully human-curated benchmark comprising
  405 context-task pairs and 5,348
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:34:18+00:00'
  input_hash: 3b26441cb72eabd382cd1d118b8f45d0e64fceb77b6aecbff5bf0e2ef10277d0
---

# CL-bench Life: Can Language Models Learn from Real-Life Context?

CL-bench Life, built by Tencent Hunyuan with Fudan University, is a fully human-curated benchmark of 405 context-task pairs and 5,348 validation rubrics covering three context types: communication and social interaction (chats, meetings, community discussions), fragmented information and revisions (notes, public information, revision histories), and behavioral records (game logs, digital footprints, self-tracking data). Contexts are self-contained so models need no external retrieval; GPT-5.1 (high reasoning) serves as judge with binary rubrics requiring all rubrics to pass, and human spot-checks show over 90% evaluation accuracy. Among ten frontier models tested (reasoning mode, averaged over three runs), the best score was GPT-5.4 at 19.3% task resolution versus a 13.8% average; fragmented information was hardest, with self-tracking trajectories the hardest subtype (best only 10.4%). Reasoning generally helps but gains diminish with reasoning tokens, scores correlate only weakly with context length, "misusing context" is the dominant failure mode (over 76% for many models) with role confusion prominent in group chats, GPT-5.4 drops to 1.7% without context, and Pass@k saturates after k=8 while Pass^k falls steeply—indicating the bottleneck is in-context learning itself.

## Practical use

Useful for understanding frontier models' actual reasoning performance and failure modes on real-life contexts (group chats, personal profiles, behavioral logs); researchers can adopt its three-way context taxonomy, context-decoupled rubric design, judge consistency (Cohen's kappa 0.710–0.773), thresholds, and Pass@k/Pass^k methods when designing or choosing in-context learning evaluations.

## Evidence and limitations

Evaluation relies on GPT-5.1 as judge, which is costly, and smaller or open-source judges show bias; the benchmark covers text-only contexts with no multimodal data. Scores come from three runs via official APIs and depend on API version and reasoning tier; context construction details are not fully disclosed due to policy constraints, and results reflect model performance at the time of the report's evaluation, not a judgment of current product capabilities.

[Source](https://raw.githubusercontent.com/Tencent-Hunyuan/CL-bench/main/clbench-life-paper.pdf)
