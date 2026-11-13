---
article_id: 2544b8253922180d1c88
source_content_hash: 5bfb5a32bf04a65306bfd1b56aef4b704e1e982f65623bade3d7ec6b03db0d30
source_summary_hash: 2570a27c34c9b38e82cab5a3cd14c2b1e6b436720dbfb73b532f9ed5f2285c9d
generated_at: '2026-11-13T10:52:10+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: These examples are a warning that feature visualizations may be unhelpful
  or actively mislead
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:14+00:00'
  input_hash: 35cc66e0267f4d1ff5cb16542de2ff92e3cf0dc97c8acebfd1272929d59cbf63
---

# Circuits Updates - April 2025

This update uses attribution graphs to analyze a failed jailbreak of Haiku, finding the model also refuses benign detection questions with similar spelling; intervention experiments support an explanation in which refusal openers and topic jointly drive subsequent erroneous wording, but the root cause of the initial refusal was not found. The article also shows how overly narrow data distributions can mislead feature naming, reports that six of the ten most densely activating CLT features have plausible explanations, and offers advice on skill-building for mechanistic interpretability research.

## Practical use

Provides an exemplar of interpretability experiments moving from graph-structure hypotheses to testing via input variants and interventions, and reminds researchers to validate feature labels with diverse data.

## Evidence and limitations

The content is preliminary research; error nodes in attribution graphs hinder root-cause explanation, and the claim that the model saw similar jailbreaks in training remains speculation. Semantic explanations of dense features are uncertain, and CLT geometric conclusions cannot be directly applied to SAEs.

[Source](https://transformer-circuits.pub/2025/april-update/index.html)
