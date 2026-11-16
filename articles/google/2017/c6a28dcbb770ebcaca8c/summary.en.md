---
article_id: c6a28dcbb770ebcaca8c
source_content_hash: 1b8f67cebb816cb32ee60f5dd60f57f7f3b10a90b54ea42c76609bfba801e86a
source_summary_hash: 999665bebb94304a3c9258ca0d2053ee2a9690dfa68cd1baabea5a1d630f009a
generated_at: '2026-11-16T11:11:57+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Our initial investigations show that our agents perform well on these
  mini-games
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:11:58+00:00'
  input_hash: 217ccf87b3c85b4040ddd9d9b4258e8e760670ff22a2abb3e31e062144b124e2
---

# DeepMind and Blizzard open StarCraft II as an AI research environment

SC2LE supplied Blizzard's machine learning API and first Linux tools, anonymized replays, DeepMind's open-source PySC2, reinforcement-learning mini-games, and a joint paper, providing interfaces and benchmarks for StarCraft II research. The environment features delayed rewards, partially observed maps, multiple sub-goals, and a large hierarchical action space; agents performed well on mini-games, but strong full-game baselines including A3C could not win even against the easiest built-in AI. Blizzard then planned to grow replays from 65,000 to over half a million to support imitation learning, sequence prediction, and long-term memory research.

## Practical use

Researchers could use the API, feature layers, mini-games, and replays to construct tasks, reproduce baselines, and separately evaluate exploration, planning, imitation learning, and related abilities.

## Evidence and limitations

Full-game failures describe only the tested early baselines, not an upper bound on AI capability. Replay expansion was a commitment at the time, and the article did not demonstrate that subsequent deep reinforcement-learning breakthroughs had occurred.

[Source](https://deepmind.google/blog/deepmind-and-blizzard-open-starcraft-ii-as-an-ai-research-environment)
