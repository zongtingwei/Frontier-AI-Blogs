---
article_id: e636241aa38390682555
source_content_hash: 75dd57ad25f870bf860e6236080805c7a2f9e2d442b6f4b7e7666bdf73bb731d
source_summary_hash: aa834521929732af784dbde75e428589ab6f76042e6858216bbb7840b25b5afc
generated_at: '2026-11-13T10:54:56+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The bot learned the game from scratch by self-play, and does not use
  imitation learning or tree search.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:11+00:00'
  input_hash: 13df7e801f4d8212ba3bd9b1e4efb42e199df6266e02ca0cf6f34ba9b62d0218
---

# Dota 2 1v1 Bot

The article introduces a Dota 2 bot trained from scratch via self-play, without imitation learning or tree search. The authors report that the bot beat several top professional players in standard tournament-rules 1v1 matches and won a best-of-three against Dendi at The International, with actions per minute similar to an average human player. Predicting opponent actions and handling unfamiliar situations are presented as capability demonstrations, with five-player team coordination set as the next goal.

## Practical use

Useful for understanding self-play's research value in environments with hidden information and adversarial decision-making, and the challenges of extending from solo play to team coordination.

## Evidence and limitations

The reported results are limited to 1v1 rules and do not indicate full five-player team capability. The article provides no training cost, complete evaluation protocol, or evidence of transfer to real-world tasks.

[Source](https://openai.com/index/dota-2)
