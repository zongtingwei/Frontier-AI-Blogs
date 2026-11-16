---
article_id: aaba164317379213e632
source_content_hash: b39a6c1a9575f187bbf96d1682835503787f8c57f2d30ebd85bca3e43de60e9f
source_summary_hash: 6159e8d270c8693468422369819790248bce0c62bc7ad144997207f8002e3d14
generated_at: '2026-11-16T11:05:33+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: SIMA agents trained on a set of nine 3D games from our portfolio significantly
  outperformed all specialized agents
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:33+00:00'
  input_hash: a4baaa3bd06cabb6431695e4dbff4bdfc359d94ca190ce85d6f093757100dc45
---

# SIMA: A Generalist AI Agent for 3D Virtual Environments

DeepMind presents SIMA (Scalable Instructable Multiworld Agent), a generalist 3D agent that takes only screen images and natural-language instructions as inputs and outputs keyboard and mouse actions, requiring no game source code or bespoke APIs. Teaming with eight game studios, it was trained on nine games (e.g., No Man's Sky, Teardown) and four research environments including a Unity-built Construction Lab, using data from paired human players where one instructed the other. Evaluation covered about 600 basic skills completable within roughly 10 seconds and nearly 1500 tasks; SIMA trained across nine games significantly outperformed agents specialized to each single game, and performed nearly as well on unseen games as agents trained specifically on them.

## Practical use

Demonstrates an agent design paradigm achieving cross-environment transfer through a human-like interface of images and language; its data collection method and evaluation setup are useful references for agent and embodied-AI research.

## Evidence and limitations

Early-stage research: current evaluation covers only simple skills of about 10 seconds, below human level, and does not address multi-step tasks requiring high-level planning; performance depends on language training, and without language the agent behaves appropriately but aimlessly.

[Source](https://deepmind.google/blog/sima-generalist-ai-agent-for-3d-virtual-environments)
