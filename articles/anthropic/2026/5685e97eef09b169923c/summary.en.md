---
article_id: 5685e97eef09b169923c
source_content_hash: 3a0966b6a90dffa8b6de969a26601d523733dd71d8059a2c559c194c01af4065
source_summary_hash: 219ff6d99f7a0354073cfa979a5546c9622fe9275509ccbc685e68b9ce6358b8
generated_at: '2026-12-23T01:40:28+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'We’re launching Opus 5.6 and Sonnet 5.6: two much more intelligent
  models for coding, analysis, and design'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:41:48+00:00'
  input_hash: 33e222fad7a314e6891f7281d08019835dafbea127c5398624f0ebc3dc71eb3a
---

# Claude Opus 5.6 and Claude Sonnet 5.6

Anthropic released Claude Opus 5.6 and Sonnet 5.6 at the same prices as their predecessors. Opus 5.6 shows notable gains over Opus 5.5 in vision and spatial perception, coding, and scientific research, scoring 57.6% vs 47.3% on FrontierCode 2.0; Sonnet 5.6 becomes the default model on the Free plan and found 94% of planted errors while auditing a 540-page document, up from 65% for Sonnet 5.5. On safety, Opus 5.6 was determined to reach the biological capability threshold CB-2 without safeguards, triggering classifiers for biology, cybersecurity, cryptography, and LLM pretraining research that redirect requests to an older model; Sonnet 5.6 did not reach CB-2 and has no LLM pretraining research classifier, its cybersecurity classifier matches the previous Opus 5.5/Sonnet 5.5, and its biology safeguards are the first applied to a Sonnet model.

## Practical use

Readers get the two models' concrete benchmark scores across coding, vision, legal, and medical tasks compared with predecessors and competitors, API pricing and Fast mode details, plus the scope of restrictions where biology, cryptography, and LLM pretraining research requests are blocked or redirected—useful for choosing a model and avoiding misfires.

## Evidence and limitations

Benchmark results are officially self-reported or internally evaluated (CVE Rediscovery was run with safeguards off, RoboDojo Sim is vendor self-testing), and early tester feedback is company-reported and independently unverifiable. The safety classifiers are conservative and may misblock legitimate requests; the company says it will narrow the safeguards as false positives decline.

[Source](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)
