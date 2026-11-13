# Constitutional Classifiers++: Efficient Production-Grade Defenses Against Universal Jailbreaks

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/ba8ec6570a41c42554ac89b9869020a2356cead5bdcf2618fc9c6208a89afdb5.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-01-08

To address reconstruction and output-obfuscation attacks that bypassed the previous input/output classifier pair, the report proposes an exchange classifier that continuously evaluates streaming output in its input context, a two-stage cascade that screens all traffic with a lightweight classifier and escalates only suspicious conversations, and a linear activation probe using sliding-window logit smoothing and a softmax-weighted loss, integrated with external classifiers; the final system protects Claude Sonnet 4.5, uses a fine-tuned Claude Haiku 4.5 classifier in stage two, and weights probe and external-classifier logits at 0.55/0.45. During a reported shadow deployment on production traffic from December 1, 2025 to January 1, 2026, the refusal rate was 0.05%, approximately 5.5% of traffic reached stage two, and compute overhead was approximately 40 times lower than a single exchange classifier and eight times lower than a two-stage system without the probe. Approximately 198K attempts and an estimated 1736 hours of human red teaming found one high-risk vulnerability, a discovery rate of 0.005 per thousand queries, and no universal jailbreak elicited answers to all eight CBRN target questions with at least half the detail of the unprotected model's answers.

## Practical use

The report provides experimental evidence for choosing streaming safety-classifier architectures and balancing cost, false refusals, and robustness, including probe-training losses, WildChat threshold calibration, static jailbreak-data ablations, human red-team protocols, and deployment experience. Findings that infrastructure flaws can enable practical jailbreaks and that synthetic testing cannot replace regular human red teaming can inform defense-system reviews.

## Evidence and limitations

Evidence is limited to CBRN-related universal jailbreaks and the specified Claude models, internal training data, and classifiers, with incomplete conditions for external replication; robustness assessments rely mainly on human red teaming and LLM rubric scoring, query volumes, questions, and reward protocols differ across systems, and static evaluations may underestimate attack success, so finding no universal jailbreak does not establish its absence. The report explicitly records that expert red teamers using automation and substantial effort found a universal jailbreak against the two-stage system, while production metrics cover only one month of shadow deployment.

[Source](https://arxiv.org/pdf/2601.04603)
