# More on Dota 2

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-08-16

OpenAI describes how self-play reinforcement learning improved its Dota 2 1v1 bot in roughly one month from barely matching 7.5k MMR semi-pro players to beating top professionals including Dendi and Sumail, with the Dendi win on August 11 following the first RL results in March. The bot uses the same observation features and bot API actions as humans, trained under standard tournament rules with minor human tweaks. The post also lists three exploitation methods found by players at The International (creep pulling, Orb of Venom plus Wind Lace, and level-1 Raze) and details the cloud infrastructure for running Dota.

## Practical use

Useful for understanding the timeline and evaluation methods (TrueSkill, matches against pros) by which self-play RL progressed from sub-human to superhuman play, plus training interface and reward design, and the data pipeline collecting 5.8 million expert replays for behavior cloning toward 5v5.

## Evidence and limitations

Limited to 1v1 and does not cover 5v5; the agent's internal architecture is not disclosed. Match results come from official reports and simulated data, and the player-discovered exploits show the bot can still be beaten in situations outside its training distribution.

[Source](https://openai.com/index/more-on-dota-2)
