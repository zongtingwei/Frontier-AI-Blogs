# More on Dota 2

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-08-16

The article reviews how the Dota 2 1v1 bot progressed via self-play and system improvements from barely competing with skilled players to beating top professionals in about a month. The bot observed and acted through the game API, used win/loss and basic metric rewards, and relied on an item-build whitelist, a separately trained opening creep-blocking policy, and some manual adjustments. The article also discloses several exploitative strategies players found, plus cloud engineering details and replay data collected for later research.

## Practical use

It provides a real-world case of a competitive self-play system spanning interfaces, rewards, and training operations, and reveals the gap between top-tier match results and out-of-distribution robustness.

## Evidence and limitations

The results apply to standard 1v1 rules and do not mean the full 5v5 game is solved; the system involved manual constraints and patches, and core algorithmic details were not disclosed at the time.

[Source](https://openai.com/index/more-on-dota-2)
