---
article_id: be84f3d01add7fe83fa8
source_content_hash: 8359e07047ac1b6886fa00aea7315f616249df708cb01bc3891d8c966880a6ef
source_summary_hash: 573957c7fb67c04fb27550b347915804bbe460c76d26986d080f2cc0bf5b04e4
generated_at: '2026-11-13T10:51:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We show that training the student and teacher iteratively, rather than
  jointly, can produce interpretable teaching strategies.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:06+00:00'
  input_hash: dad7b0d6e9cdb3bf8c27a78b17327231489033ffbe8ef1c3fc81a0a2b1dfbe05
---

# Interpretable and pedagogical examples

The article studies how neural network teachers can select or generate teaching examples that are both effective and understandable to humans, proposing iteratively training the teacher and student instead of jointly training them. Interpretability is assessed by the similarity of teaching strategies to domain intuition strategies and by experiments on how well these strategies teach humans. The paper reports that the approach applies to teaching rule-based, probabilistic, Boolean, and hierarchical concepts.

## Practical use

It offers training and evaluation ideas for machine teaching and interpretable example generation, emphasizing checking both a strategy's intuitiveness and its actual effect on human learning.

## Evidence and limitations

Only an abstract is available; the page does not describe the training procedure, human experiment scale, or quantitative results, so the size of teaching gains and generality cannot be judged.

[Source](https://openai.com/index/interpretable-and-pedagogical-examples)
