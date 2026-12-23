---
article_id: 4e439d39ec23df15f1ef
source_content_hash: 5e0ada333a2c6b71f62ef74d313f2c864f3a40ebac425bd444b104e710bd9d7f
source_summary_hash: 0820b6b1999663cd92d164af81d4f10c781ec49463e8b33582d5d4ad006bd911
generated_at: '2026-12-23T01:40:29+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: build a test set from old pull requests that introduced bugs you later
  fixed
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:41:50+00:00'
  input_hash: d7e9812f0c51923e4bee06af5d2687c9f959c8fb1a078e17c325e9be2caa08c0
---

# Tune code review with /eval-builder

The blog introduces the /eval-builder command, run from a repository root, to test how well /code-review performs on your own code. It builds a test set from past pull requests that introduced bugs you later fixed, runs /code-review on the code state at merge time, and reports which bugs would be caught. For missed bugs, you can add review rules in REVIEW.md and rerun the eval to verify improvements.

## Practical use

Helps teams validate code review against their own historical bugs and iteratively improve review accuracy by adding REVIEW.md rules.

## Evidence and limitations

/eval-builder is in beta, restricted to eligible Claude subscriptions; building test sets and running evals count toward usage.

[Source](https://claude.com/changelog/eval-builder-for-code-review-beta)
