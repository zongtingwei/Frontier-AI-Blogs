# SIMA: A Generalist AI Agent for 3D Virtual Environments

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-03-13

DeepMind presents SIMA (Scalable Instructable Multiworld Agent), a generalist 3D agent that takes only screen images and natural-language instructions as inputs and outputs keyboard and mouse actions, requiring no game source code or bespoke APIs. Teaming with eight game studios, it was trained on nine games (e.g., No Man's Sky, Teardown) and four research environments including a Unity-built Construction Lab, using data from paired human players where one instructed the other. Evaluation covered about 600 basic skills completable within roughly 10 seconds and nearly 1500 tasks; SIMA trained across nine games significantly outperformed agents specialized to each single game, and performed nearly as well on unseen games as agents trained specifically on them.

## Practical use

Demonstrates an agent design paradigm achieving cross-environment transfer through a human-like interface of images and language; its data collection method and evaluation setup are useful references for agent and embodied-AI research.

## Evidence and limitations

Early-stage research: current evaluation covers only simple skills of about 10 seconds, below human level, and does not address multi-step tasks requiring high-level planning; performance depends on language training, and without language the agent behaves appropriately but aimlessly.

[Source](https://deepmind.google/blog/sima-generalist-ai-agent-for-3d-virtual-environments)
