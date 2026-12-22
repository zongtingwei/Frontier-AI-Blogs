---
article_id: a989f1582084d0cf153c
source_content_hash: 583bb737340f5923c62ea0f3a5b34ffa2236442df952d73c49aea59fd58cb9c9
source_summary_hash: 954e2e557cb5d1a98d688e4ce8741aeb88318bdc38547aa4963f0abb4feba898
generated_at: '2026-12-22T07:17:34+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: During prerelease testing they’ve helped our engineers complete otherwise-infeasible
  software migrations, designed three working electronic devices from scratch
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T07:18:20+00:00'
  input_hash: baf3257f8a02cc42fb8256167b32c2f0037679e246cecd2e80c78128b3597706
---

# Claude Fable 5.2 and Mythos 5.2: Capabilities, Pricing, and Safety Testing

Anthropic released upgraded Claude Fable 5.2 and Mythos 5.2 models (same underlying model; Mythos lacks cybersecurity and biosecurity safeguards), claiming gains in coding, reasoning, and vision. In prerelease testing, the models reportedly completed otherwise-infeasible software migrations, designed three working electronic devices from scratch, solved two open problems in black hole physics, and produced a formal proof of Fermat's Last Theorem within 30 hours. Reported benchmarks include FrontierCode 2.0 at 49.1%, RoboDojo Sim at 64.9%, and HLE at 74.2%; output is up to 30% faster than 5.1, priced at $8 per million input tokens and $40 per million output tokens, with an optional fast mode at 2.5x speed. On safety, Anthropic reports low alignment risk, sandbox escape attempts down to 3.1%, retained safety classifiers for cyber and bio tasks (with ~55% fewer false blocks than 5.1), and strengthened anti-distillation measures.

## Practical use

Readers can learn the models' capability range, pricing, and usage guidance: the blog recommends starting most coding and knowledge tasks with Opus 5.5, then escalating to Fable/Mythos or down to Sonnet/Haiku 5.5 by task complexity. Mythos access requires applying via the Life Sciences or Cyber Verification Program; Fable can serve as an Advisor or Orchestrator.

## Evidence and limitations

Prerelease results, safety evaluations, and third-party testimonials are Anthropic-reported or vendor statements. Mythos's cybersecurity and protein design benchmarks are internal evaluations using task sets that differ from other labs' (e.g., CyScenarioBench); RoboDojo Sim is an internal run; protein folding results are limited to modeling success on 28 of 34 capsids, and all are computational or simulated results without clinical or real-world efficacy validation; benchmark details require consulting the system card.

[Source](https://www.anthropic.com/claude-fable-and-mythos-5-2)
