---
article_id: 96177c64cb90cf0a8a02
source_content_hash: e570592334b60eaae92f388aeee382e5dade98fa4aa32283125b63b678dc772c
source_summary_hash: 67f9b173ed123903942b5b9e0bb78128a7ab8a4811b63b283d545e00abf03262
generated_at: '2026-11-13T15:25:25+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: no attack on this system successfully elicited responses to all eight
  target queries comparable
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:13+00:00'
  input_hash: bb2c91c6f792eade823057b574e8e7d8d16f3b220eaa5d4a2cac1fb402bdf6bd
---

# Constitutional Classifiers++: Efficient Production-Grade Defenses Against Universal Jailbreaks

To address reconstruction and output-obfuscation attacks that bypassed the previous input/output classifier pair, the report proposes an exchange classifier that continuously evaluates streaming output in its input context, a two-stage cascade that screens all traffic with a lightweight classifier and escalates only suspicious conversations, and a linear activation probe using sliding-window logit smoothing and a softmax-weighted loss, integrated with external classifiers; the final system protects Claude Sonnet 4.5, uses a fine-tuned Claude Haiku 4.5 classifier in stage two, and weights probe and external-classifier logits at 0.55/0.45. During a reported shadow deployment on production traffic from December 1, 2025 to January 1, 2026, the refusal rate was 0.05%, approximately 5.5% of traffic reached stage two, and compute overhead was approximately 40 times lower than a single exchange classifier and eight times lower than a two-stage system without the probe. Approximately 198K attempts and an estimated 1736 hours of human red teaming found one high-risk vulnerability, a discovery rate of 0.005 per thousand queries, and no universal jailbreak elicited answers to all eight CBRN target questions with at least half the detail of the unprotected model's answers.

## Practical use

The report provides experimental evidence for choosing streaming safety-classifier architectures and balancing cost, false refusals, and robustness, including probe-training losses, WildChat threshold calibration, static jailbreak-data ablations, human red-team protocols, and deployment experience. Findings that infrastructure flaws can enable practical jailbreaks and that synthetic testing cannot replace regular human red teaming can inform defense-system reviews.

## Evidence and limitations

Evidence is limited to CBRN-related universal jailbreaks and the specified Claude models, internal training data, and classifiers, with incomplete conditions for external replication; robustness assessments rely mainly on human red teaming and LLM rubric scoring, query volumes, questions, and reward protocols differ across systems, and static evaluations may underestimate attack success, so finding no universal jailbreak does not establish its absence. The report explicitly records that expert red teamers using automation and substantial effort found a universal jailbreak against the two-stage system, while production metrics cover only one month of shadow deployment.

[Source](https://arxiv.org/pdf/2601.04603)
