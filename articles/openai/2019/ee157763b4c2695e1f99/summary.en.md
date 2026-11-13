---
article_id: ee157763b4c2695e1f99
source_content_hash: ccf77779ae029585fa8178e9695bf41d7c0996fb911e492ea0f6ba2816da460a
source_summary_hash: 0d3cfd264e52e6dbdfd361b429c60e78213ccdcdc1092e56e664a8fdc0ae2682
generated_at: '2026-11-13T10:56:15+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The surprising power of today’s RL algorithms comes at the cost of
  massive amounts of experience,
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:11+00:00'
  input_hash: 9909446bd04002d835bd97baafabf34bc6683d65619ef56ffc056163b0f4df69
---

# OpenAI Five defeats Dota 2 world champions

The article reports that OpenAI Five defeated world champions OG in two live games in a row, and demonstrated the ability to team up with humans without training specifically for cooperation. OpenAI attributed the main progress to training scale: the system trained for ten months with roughly 45,000 years' worth of simulated self-play, an eightfold increase in training compute over the earlier stage. The team also described tooling for continued training across model and game-rule changes, and announced plans at the time to run public experiments via Arena to test whether the system could be reliably beaten.

## Practical use

Provides a case study for large-scale reinforcement learning engineering covering long-duration training, parameter transfer across changes, and public adversarial testing, and shows self-play strategies can transfer to human-AI teaming.

## Evidence and limitations

The final version used only 17 heroes, and an expanded hero pool had not reached professional level. Evidence on human-AI cooperation came mainly from demonstrations and tester feedback, and the huge training experience required limits real-world applicability.

[Source](https://openai.com/index/openai-five-defeats-dota-2-world-champions)
