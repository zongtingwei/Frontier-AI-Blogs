---
article_id: a01aee818330be8c2154
source_content_hash: 4b74fdbf8e79238f6e545278c95a1a494d6cae3d79c1f76faceec4b43f62837a
source_summary_hash: 83ad744047b17b13e126359dd83ad4c0c872658353376ec540a96886e0d2987b
generated_at: '2026-12-05T00:43:04+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The RL stage teaches models how to, among other things, solve science
  problems
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-12-05T00:44:50+00:00'
  input_hash: 86cd5213db157045149a9de46619a69ad2880ffe0aaa0860564438a68bfad510
---

# Measuring model capabilities for pacing the frontier

Jared Kaplan responds to OpenAI chief scientist Jakub Pachocki's proposal to use pretraining loss (perplexity) as a shared 'pacing' metric for AI progress, publishing Anthropic's pretraining loss curve and internal capabilities index (AECI) data. He argues loss has three drawbacks: it does not reflect capability gains from large-scale RL (GPT-4o to o3 showed nearly unchanged loss while AECI rose from 127 to 149), it can be gamed by reasonable training choices, and capping pretraining alone would push labs toward RL-heavy paths. Anthropic reports most Claude frontier models trained this year used under 1e26 FLOPs, showing compute metrics have been outpaced by algorithmic progress; he proposes pacing via combined metrics (post-training capability, ability to evade oversight, degree of AI-accelerated AI research) with embedded independent evaluators.

## Practical use

Quantified arguments and counterexample data on using loss as a frontier pacing metric, discussion of pretraining-vs-RL alignment trade-offs, and design ideas for multi-metric pacing with independent evaluation.

## Evidence and limitations

Loss and AECI data are self-reported by labs and not directly comparable across the two loss scales; alignment and oversight arguments are preliminary and indirect, with the author acknowledging no mature science of alignment yet. Model evaluation figures come from Anthropic's internal test setup and are not fully equivalent to public benchmarks.

[Source](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier)
