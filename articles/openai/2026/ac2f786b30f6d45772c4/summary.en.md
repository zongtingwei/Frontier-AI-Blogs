---
article_id: ac2f786b30f6d45772c4
source_content_hash: 35d556011d82733a3f90d7d92093b0753c80b749a539e3633512417120b46b23
source_summary_hash: 4e66c72dd45166b05d55fc6b6ff79b3cdcf80be205aba970c82354a36cf83e46
generated_at: '2026-12-16T03:46:57+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: design new protein shapes and the sequence of their chemical building
  blocks using only reasoning and code
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:48:17+00:00'
  input_hash: d8b24748c66b0f28fbba3f2e945bf60f18176a02243ed64424f154be0ddd812b
---

# GPT-6 models demonstrate intrinsic protein-design capabilities

OpenAI's GPT-6 series models can design protein structures, sequences, and predict molecular docking using only reasoning and general code, without calling specialized biology models. In computational evaluations, the latest models matched or beat specialized models on most of 14 protein tasks, but full protein structure prediction still lagged clearly (internal models averaged TM-score 0.38 vs ESMFold2's 0.93). In wet-lab experiments with Onava, 35 of 322 minibinders (10.9%) showed binding positivity; sequence-redesigned minibinders reached 85% (75/88) on MDM2, 62% on VEGF-A, and 14% on PD-1; antibody binding-loop redesign showed binding in 128 of 182 cases (70%).

## Practical use

Readers get concrete performance data for a general-purpose model on backbone generation, sequence redesign, motif scaffolding, docking prediction, and mutation-effect ranking, plus details of the wet-lab pipeline (candidate screening aided by specialized models like SolubleMPNN and ProteinMPNN) for translating designs into verifiable lab results.

## Evidence and limitations

The design pipeline still relied on specialized models like Boltz-2 and ESMFold2 for candidate screening, and does not demonstrate end-to-end zero-shot minibinder generation; high scores on sequence-inference benchmarks may partly reflect memorization. Binding evidence is limited to binding positivity—specificity, stability, bioactivity, and therapeutic effect were not verified; some public benchmark data may have appeared in training, and company-reported results and preprint conclusions are for reference only.

[Source](https://openai.com/index/gpt-6-models-demonstrate-intrinsic-protein-design-capabilities)
