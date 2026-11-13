---
article_id: ae464193ad63ce6d119d
source_content_hash: 62bf5d7f5b49b356b98d3a8b89fdb8552bcc5331c396d4029f68d8a25e176899
source_summary_hash: b66df8ed5f10644247de8b8354b97b6c04c63996eb1fcd7811e8802dda7eb005
generated_at: '2026-11-13T10:45:41+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Astra followed the safeguards in the prompt and prepared changes with
  evidence our team could review.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:10+00:00'
  input_hash: fc8a8ba17d893a0a8b2833e80c5df96e9908dc7843b882ada6abdcf1d7fc5c08
---

# Maintaining software with the GPT-6 family

The article shares how OpenAI's core experimentation team used GPT-6 Astra and GPT-6.1 Sol to remove dead code, stale experiments, and optimize tests, combining runtime data, project records, and human review as evidence. The team reports merging over 1,400 maintenance PRs, deleting more than 800,000 lines of code, with observed image size reductions and faster CI. In a specific stale-experiment audit, Sol Ultra found about 92% as many findings as Astra Ultra at roughly 14% of its API cost.

## Practical use

Provides a method for starting with small task pilots, collecting runtime evidence, comparing model costs, and gradually expanding audit scope, suited to planning code cleanup and performance maintenance.

## Evidence and limitations

It is an internal case study with limited-scope model comparisons and cannot be taken as a general efficiency guarantee. Some CPU gains are estimated, Sol missed one class of dependency feature flags, and some suggestions exceeded their expected benefit in complexity.

[Source](https://developers.openai.com/blog/maintaining-software-with-the-gpt-6-family)
