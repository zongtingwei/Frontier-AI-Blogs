---
article_id: 9674175d11a5e1500e26
source_content_hash: 3577e2a8f837b8efd7459b70da19f2e6742e632c95f0830a50dd0406f12f44a4
source_summary_hash: 8c2334e1ccd7096f363d90fca67222165f12b8a0dd7629865c809126d913b7fc
generated_at: '2026-12-13T12:41:25+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a three-agent architecture—planner, generator, and evaluator—that produced
  rich full-stack applications over multi-hour autonomous coding sessions
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:23+00:00'
  input_hash: 52f2f6f24c05b390cb69079e9f7e2b22bcc52472e4c88267aad26b20fa21b7a0
---

# Harness Design for Long-Running Application Development

Anthropic's blog describes a multi-agent harness for long-running autonomous app development, borrowing the GAN idea of a generator-evaluator setup. Four scoring criteria (design quality, originality, craftsmanship, functionality) turn subjective design judgments into scoreable items, and a three-agent system of planner, generator, and evaluator—where the evaluator tests the app live via Playwright and accepts work against sprint contracts—drives multi-hour autonomous coding. In frontend design experiments iterative scores rose steadily; in full-stack experiments with Opus 4.5 the harness output was clearly better than a single agent (e.g., a playable game core), and with Opus 4.6 the sprint structure could be removed while still running coherently for over two hours, with the evaluator still finding gaps like a stubbed audio-recording implementation.

## Practical use

Transferable practices include decomposing subjective quality into scoreable criteria with few-shot calibration of the evaluator, using an independent evaluator tuned to be skeptical to counter self-assessment leniency, connecting planning and implementation via file communication and sprint contracts, and, after model upgrades, removing components one by one to see which parts of the harness still matter.

## Evidence and limitations

Conclusions rest on the authors' small self-reported case experiments (a retro game generator, a browser DAW), at high cost (~4 hours and $124 in token costs per run); outputs still had minor layout issues, undiscovered deep bugs, and rough AI-integration UX, and the evaluator is of limited use for unverifiable dimensions like musical taste. The comparisons are the authors' subjective assessments rather than systematic benchmarks.

[Source](https://www.anthropic.com/research/harness-design-long-running-apps)
