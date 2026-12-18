---
article_id: 7e4bda609cfe4368df86
source_content_hash: bb78639108f90ceef731a93c12cbf6a18f4f19b971159862ddbf59c68858297d
source_summary_hash: ecfda8281bba926d9709825b14882c587629fc09da5404f62ccfcd223ed52227
generated_at: '2026-12-18T02:48:50+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: given sufficient compute. In the span of a month
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:49:50+00:00'
  input_hash: c78f6acd0e73e3b1b575a57151bd7f9e0c0233f1e571cd92a7a1e9d229804598
---

# More on Dota 2

OpenAI describes how self-play reinforcement learning improved its Dota 2 1v1 bot in roughly one month from barely matching 7.5k MMR semi-pro players to beating top professionals including Dendi and Sumail, with the Dendi win on August 11 following the first RL results in March. The bot uses the same observation features and bot API actions as humans, trained under standard tournament rules with minor human tweaks. The post also lists three exploitation methods found by players at The International (creep pulling, Orb of Venom plus Wind Lace, and level-1 Raze) and details the cloud infrastructure for running Dota.

## Practical use

Useful for understanding the timeline and evaluation methods (TrueSkill, matches against pros) by which self-play RL progressed from sub-human to superhuman play, plus training interface and reward design, and the data pipeline collecting 5.8 million expert replays for behavior cloning toward 5v5.

## Evidence and limitations

Limited to 1v1 and does not cover 5v5; the agent's internal architecture is not disclosed. Match results come from official reports and simulated data, and the player-discovered exploits show the bot can still be beaten in situations outside its training distribution.

[Source](https://openai.com/index/more-on-dota-2)
