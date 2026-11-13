---
article_id: 839d8c96d55237e5dd56
source_content_hash: 4c20f7e67dab828865b1a985facd67080290a016dfbf52fc8856da1b19c1032b
source_summary_hash: fe12deccd646118bfe738d57359cecba5e8a975f1d4850e1c6cadc81243b0e5c
generated_at: '2026-11-13T15:45:40+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: These results show that GRAM enables robust capability removal via
  architectural separation during training.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:47:02+00:00'
  input_hash: 96977ee41fbe5c62b2e5c53cd329d6fd60d6858666a750424fd3ce5138367df7
---

# GRAM: Controlling access to model capabilities through modular pretraining

The report introduces gradient-routed auxiliary modules (GRAM), adding small domain-specific modules to Transformer MLP layers, controlling forward activation and gradient updates through data labels, and assigning separate optimizers to different parameter groups so that removing modules at inference restricts corresponding capabilities while preserving general capabilities. Using synthetic stories and data on virology, cybersecurity, nuclear physics, and Lisp code, its 800-million-parameter experiments train on 16 billion core and 160 million auxiliary tokens, convert validation cross-entropy into equivalent compute ratios relative to baselines, and test capability recovery through limited-data fine-tuning; GRAM generally approaches models trained separately on filtered data, uses one-fifth of their training compute across five capability configurations, and resists capability recovery better than post-hoc MaxEnt unlearning. Retained capabilities remain relatively stable when multiple modules are combined, and a 400-million-parameter experiment with adjusted module sizes and labels for only half the data achieves a forget-set compute ratio of 0.60 versus 0.85 for filtering and FT-LoRA; experiments from 50 million to 5 billion parameters generally show stronger isolation at larger scales, but primarily measure language-modeling loss and do not establish that deployment risks have been eliminated.

## Practical use

GRAM offers a pretraining approach for models that provide authorized access to different domain capabilities, with comparisons of compute costs and capability retention against data filtering, branched fine-tuning, and post-hoc unlearning. Module combinations, partially labeled training, and fine-tuning recovery tests provide experimental references for access-control research.

## Evidence and limitations

Evaluation relies mainly on cross-entropy and fitted compute ratios, while recovery tests use fixed, limited data budgets and cannot rule out recovery under stronger attacks; highly overlapping capabilities may resist clean separation, and effects at frontier scale, in production, or after instruction tuning or RLHF remain unverified. The 2-billion- and 5-billion-parameter settings each have only one run, and the unusual retention gains at 5 billion parameters coincide with a switch to heterogeneous gradient accumulation while retaining, without a corresponding reduction, an auxiliary-data sampling factor previously increased to compensate for uniform accumulation, so those gains cannot be attributed simply to scale; the proposed mechanism behind the advantage with partial labels remains hypothetical.

[Source](https://arxiv.org/pdf/2607.08077)
