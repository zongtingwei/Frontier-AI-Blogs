---
article_id: 41ce725530adfaa57d3e
source_content_hash: 773381294a01376c8861fbbc6ef1f7fb29cbdaf3a4f144b5604311ce73a72dec
source_summary_hash: c99a2526776a5592eacb1d43ac0c885784340a96e0061e9ccb2b151b2d8ec7ea
generated_at: '2026-12-13T12:41:40+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a refusal rate of 0.05% on harmless queries
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:26+00:00'
  input_hash: 2b70f6a20d82157781063a06f6d4674536ac6a9178b9c91bef7cf47578190c53
---

# Next-generation Constitutional Classifiers: More efficient protection against universal jailbreaks

Anthropic describes Constitutional Classifiers++, a cascaded defense in which a low-cost linear probe screens model internal activations and suspicious conversations are escalated to a set of exchange classifiers that check both inputs and outputs. Over one month of deployment on Claude Sonnet 4.5 traffic, the refusal rate on harmless queries fell to 0.05%, an 87% reduction versus the first generation; across roughly 198,000 red-team attempts totaling 1,700+ hours, only one high-risk vulnerability was found, and no universal jailbreak has been discovered. Applied to Claude Opus 4.0 traffic, the system adds about 1% compute overhead.

## Practical use

It details a concrete engineering approach—internal activation probes plus cascaded classifiers—that lowers the cost and false-refusal rate of jailbreak defenses, useful for designing conversation safety filters or evaluating trade-offs of similar protections.

## Evidence and limitations

The figures are Anthropic's self-reported red-team and deployment statistics targeting CBRN-related harmful content. The blog notes that under some jailbreaks model performance on GPQA Diamond can drop from 74% to 32%, absence of a discovered universal jailbreak does not prove none exists, and effectiveness may change as attacks evolve.

[Source](https://www.anthropic.com/research/next-generation-constitutional-classifiers)
