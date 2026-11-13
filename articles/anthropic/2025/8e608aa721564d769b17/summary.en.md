---
article_id: 8e608aa721564d769b17
source_content_hash: 1fc98231ca283186cb144050b2d0a7118255eaa576dcef6c0e6e37c6bc968799
source_summary_hash: 60ff41aea7bd6afa7ee06c06fde1a783f6499e72551154744f90306561d3a74c
generated_at: '2026-11-13T10:49:49+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we were left with 308,210 conversations (that is, around 44% of the
  total) for analysis.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:23+00:00'
  input_hash: 84f3258597f7d2e76d5daa7da12caa2b5a1b71ac7389579531688b495e6df39a
---

# Values in the wild: Discovering and analyzing values in real-world language model interactions

Anthropic filtered 308,210 subjective conversations from 700,000 anonymized Claude conversations over one week in February 2025, building a hierarchical taxonomy of values across practical, epistemic, social, protective, and personal categories. Value expression varied by task and user stance: 28.2% of conversations strongly supported user values, 6.6% reframed with new perspectives, and 3.0% strongly resisted; small anomalous value clusters were considered possibly related to jailbreaks.

## Practical use

Provides a method and open dataset for monitoring value expression in real interactions, applicable to analyzing situational adaptation, mapping user values, and spotting potential jailbreak signals.

## Evidence and limitations

Value classification is inherently ambiguous, and using Claude as a classifier may import its own biases. The data come mainly from Claude 3.5 Sonnet, a specific user base, and one time window, cannot distinguish appropriate empathy from sycophancy, and do not substitute for pre-deployment evaluation.

[Source](https://www.anthropic.com/research/values-wild)
