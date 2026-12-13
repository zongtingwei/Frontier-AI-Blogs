---
article_id: bb6ac706c8cdd78f80c8
source_content_hash: daf0b8db217e2c06011d41ae318cf9d64333c71877cffd50ee3d29715b021f6e
source_summary_hash: 9733d2fb0be04e9c7ece6dfa6c23d436635db07f76beb75a0fed2edfddd39b11
generated_at: '2026-12-13T12:42:23+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the jailbreak success rate was reduced to 4.4%, meaning that over 95%
  of jailbreak attempts were refused
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:18+00:00'
  input_hash: 2e7c09520640070b2cee87af4cca15f90516a915c445d90a917d531f872e5b8a
---

# Constitutional Classifiers: Defending against universal jailbreaks

Anthropic describes input/output classifiers trained on constitutional principles using synthetic data to filter jailbreak prompts. In automated evaluation, unprotected Claude 3.5 Sonnet had an 86% success rate against 10,000 synthetic jailbreak prompts, dropping to 4.4% with the protection; over-refusal increased by only 0.38% (not statistically significant) and compute overhead rose 23.7%. In human red-teaming, 183 participants spent over 3,000 hours over two months without finding a universal jailbreak; in a February 2025 public demo, after 339 participants made over 300,000 conversations, one person found a universal jailbreak and four passed all eight levels.

## Practical use

Shows the design, measured results, and exposed attack techniques (cipher encoding, role-play, keyword substitution, prompt injection) of constitutionally trained classifier-based jailbreak defense, useful for designing LLM safety defenses and red-team evaluation plans.

## Evidence and limitations

Results are based on a specific Claude model version and a self-selected set of jailbreak prompts; the demo environment differed from real attack scenarios (automated graders gave tighter feedback loops and no live protection updates). Anthropic also acknowledges the system cannot block all jailbreaks and must be combined with other defenses.

[Source](https://www.anthropic.com/research/constitutional-classifiers)
