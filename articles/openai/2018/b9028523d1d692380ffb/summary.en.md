---
article_id: b9028523d1d692380ffb
source_content_hash: c53310ee4c345784d4644e9a2156e518c011a71128306bd165dddec9f5b5acc6
source_summary_hash: cb17affc479f5800ee47738d1e3c09137328364c1f9b6e5a501d90ae3fded72e
generated_at: '2026-12-18T01:59:27+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: debate turns a 59.4% accurate sparse classifier into an 88.9% accurate
  debate
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:44+00:00'
  input_hash: cece3a6e5d7b8ae61398843367457a7268eca2908d9a613254ec1bb962480a1a
---

# AI Safety via Debate

The post describes an AI safety technique where two AI agents debate a question and a human judge decides the winner, aiming to provide training signals aligned with human preferences even on complex tasks humans cannot directly supervise. A proof-of-concept experiment on MNIST used a sparse classifier judge that could see only 6 non-black pixels, with two agents alternately revealing pixels and pre-declaring their claimed digit; debate improved the classifier from 59.4% accuracy to an 88.9% win rate for the honest agent on the MNIST test set. OpenAI also released a prototype website for cat-vs-dog image debates where a human plays the judge and debaters.

## Practical use

Introduces a game-theoretic approach to AI alignment that turns supervision into a debate, with a quantified MNIST baseline for comparing later debate-based alignment work; the prototype site lets readers experience debate-based judging firsthand.

## Evidence and limitations

The experiment is an initial proof of concept using an ML classifier rather than a human judge; the authors note the method does not address adversarial examples or distribution shift, self-play has no theoretical optimality guarantee, debate agents cost more compute, and human judges may be insufficiently capable or biased. The cat-dog debate is only a prototype site for human experimentation.

[Source](https://openai.com/index/debate)
