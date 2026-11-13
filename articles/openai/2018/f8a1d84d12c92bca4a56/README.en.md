# OpenAI Five Model Architecture: Technical Report

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/5357280b5545f8826ac8d3d9fa7146dd10191ae967ef4c1906bbbc5abc1f6bc4.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2018-06-06

This report, dated June 6, 2018, describes the neural network architecture of OpenAI Five, a reinforcement learning agent for Dota 2: structured observations from five players' perspectives include unit attributes for each hero, such as health, attack, and being attacked by heroes; orientation over the last 12 frames; absolute position; abilities, items, and modifiers such as buyback cost, cooldowns, death counts, and teleport targets, encoded through embeddings, fully connected ReLU layers (FC-ReLU), and max pooling. Inputs also include relative distances among team heroes, a nearby 8×8 terrain grid recording height, traversability, and creep occupancy, and global game state such as glyph cooldown, nighttime status, creep-wave timing, and courier items; entity encodings are grouped into enemy and allied heroes, non-hero units, couriers, and other categories, processed with FC-ReLU and max pooling, then sliced and concatenated into a 1,024-unit LSTM. The output uses dot-product attention over available action embeddings and unit attention keys, followed by softmax and sampling or argmax, to select actions and their parameters sequentially, including Offset X/Y, Move X/Y, teleport target, delay, and target unit.

## Practical use

The report illustrates how an early large-scale RL agent processed high-dimensional structured game states through entity embeddings, grouped pooling, LSTM temporal modeling, and attention-based action selection. This pipeline provides a reference for designing policy networks for multi-agent settings or complex action spaces.

## Evidence and limitations

The report consists primarily of an annotated architecture diagram, with some labels truncated, and provides no training hyperparameters, win rates, match results, or comparisons with other methods. It describes the version available at the time, not the system's current state.

[Source](https://cdn.openai.com/research-covers/openai-five/network-architecture.pdf)
