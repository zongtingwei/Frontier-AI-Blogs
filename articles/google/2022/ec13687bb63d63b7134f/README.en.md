# Emergent Bartering Behaviour in Multi-Agent Reinforcement Learning: Fruit Market Environment Technical Report

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/ac975adc6abb8a869285c2c14d45a0289f2adcba00341159e64bb8cb4306a207.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2022-05-16

DeepMind's Fruit Market environment places Apple Farmers and Banana Farmers in a partially observable 2D world where each type specializes in producing one fruit but prefers consuming the other, and must trade via 18 offer actions (e.g., 'give 1 apple for 1 banana') with nearby players. Training used 16 independent V-MPO agents (no parameter sharing), 800 parallel environments, 1000-step episodes, averaging 8e8 steps. Agents learned production, bartering, and consumption from scratch; changing fruit spawn rates moved equilibrium output and prices largely in the directions predicted by supply-and-demand microeconomics. On maps split into apple-rich, banana-rich, and neutral zones, local price differences emerged, and when neutral-zone trees were reduced to ×0.25, roughly half the agents learned 'merchant' arbitrage behavior—buying, transporting, and selling across zones—earning about 22%-32% more than pure producers. Ablations show the hunger penalty is key to trading emerging (without it, almost no exchange occurs), movement costs create opportunity costs, the A2C architecture fails to learn trading, and overly general Drop/Give actions, strict reverse-offer pairing, an Accept action, or dynamic offer actions all weaken or distort trading. The environment is planned to be open-sourced as part of the Melting Pot suite.

## Practical use

Provides MARL and agent-based computational economics researchers with a reproducible benchmark for studying the conditions under which trading, bargaining, specialization, and arbitrage emerge. The systematic ablations of design decisions (hunger penalty, movement penalty, offer mechanism, agent architecture) can directly guide the design of similar social environments and evaluation of agent capabilities.

## Evidence and limitations

Results come from the report's own simulations, and the environment embeds injected domain knowledge such as atomic exchanges; agents never learned to use the more general Drop/Give mechanism. Most parameter-sweep experiments were single runs, so randomness may affect equilibrium prices; behavior was validated only with two goods, specific reward constants, and map settings, without covering money emergence, real economic data, or non-stationary environment shifts.

[Source](https://arxiv.org/pdf/2205.06760)
