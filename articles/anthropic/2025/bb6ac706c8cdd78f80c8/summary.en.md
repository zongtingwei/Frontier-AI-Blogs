---
article_id: bb6ac706c8cdd78f80c8
source_content_hash: ec9c27dcc039d49ec9ad0e21b728de06ef3692442cf7637a71feb134a9145588
source_summary_hash: c150f04265f6abff07dda724caedba25c3e221a808f836d3fc3233e189eb0821
generated_at: '2026-11-13T10:52:47+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the jailbreak success rate was reduced to 4.4%, meaning that over 95%
  of jailbreak attempts were refused.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:03+00:00'
  input_hash: d11b5dacef7b9b35a2ce8ff5d20e7449a9a8313a0bea80fc96493250ed6ddeaa
---

# Constitutional Classifiers: Defending against universal jailbreaks

Anthropic describes generating synthetic data from content rules to train input and output classifiers that block jailbreak attacks. In an evaluation on 10,000 synthetic attacks, the protected model's attack success rate fell from 86% to 4.4%, at a 23.7% increase in compute cost. Early prototype red-teaming found no universal jailbreak meeting the ten-question standard, but in a later public demonstration four participants cleared eight gates and one method was judged a universal jailbreak, showing remaining gaps in the defense.

## Practical use

Provides a methodological reference for layered model defenses and illustrates how to separately evaluate attack success rate, refusals of benign requests, compute overhead, and public red-team findings.

## Evidence and limitations

The prototype red-team, automated evaluation, and public demonstration used different models or test conditions and cannot be interpreted as a combined result. The public demonstration focused on chemical weapons questions; results do not prove the system blocks all attacks, and automated scoring has errors.

[Source](https://www.anthropic.com/research/constitutional-classifiers)
