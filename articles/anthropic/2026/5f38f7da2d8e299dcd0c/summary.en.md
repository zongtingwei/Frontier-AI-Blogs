---
article_id: 5f38f7da2d8e299dcd0c
source_content_hash: 430117c67ef147a2e90e0ac73a18f6325f9f945fee3d36ed57855c6e6664ddaf
source_summary_hash: c79f6b2b4ce6571fee1735c46caca2fafcc9edc4dfe9ce95424ae999f1f1bb19
generated_at: '2026-11-13T10:45:41+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Use a train set that the hillclimber may read and a test set that is
  never seen.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:12+00:00'
  input_hash: ea8521c2d18abf467ba628cc51475fcb7e2f174c3f1d69617b06ba1c060181c8
---

# Automating eval design and hillclimbing with Claude

The article introduces the build-eval and hillclimb commands in the claude-api skill: first build evaluations that mirror production tasks and are human-calibrated, then iteratively modify prompts, skills or model configurations, using a held-out set to check for overfitting. The workflow emphasizes grader consistency, environment isolation, confidence intervals and noise control, reverting changes that regress. In an internal customer-support benchmark of 44 tickets, the final configuration raised accuracy on 14 held-out tickets from 78.6% to 90.5% at about one-fifth the cost.

## Practical use

Offers a concrete workflow from sample collection and grader calibration to revertible optimization, suited to building agent evaluations that track both quality and cost.

## Evidence and limitations

The example is an internal small-scale benchmark that does not directly represent production gains; multi-round configuration selection against a held-out set still risks selection bias, and score changes after modifying tasks or graders are not all capability improvements.

[Source](https://claude.dev/blog/automating-eval-design-and-hillclimbing)
