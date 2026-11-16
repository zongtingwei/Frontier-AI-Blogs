---
article_id: 0a00ec08884fbec046bf
source_content_hash: e0633ca6ab233ff134b4694bb342ac3bd1b158def6c2e38af6ae38ae79d86c4c
source_summary_hash: 02be3e113820714cef7954b3815fccb48d456a68b86ef9842a87a1051e01756a
generated_at: '2026-11-16T11:12:26+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: These components include memory (M), expert dropout (ED), attentional
  bias
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:26+00:00'
  input_hash: cb35f9c2047e0d206742aa1a1fe6a33bbec6704d392feb8a2b8015c4b9e85c3b
---

# Learning Robust Real-Time Cultural Transmission Without Human Data

Agents were trained in procedurally generated 3D navigation worlds to visit goals in a randomized order, with demonstrations supplied by an expert bot. MEDAL-ADR combines memory, expert dropout, attentional bias toward the expert, and automatic domain randomization. It enabled agents to infer and recall demonstrations in real time and outperformed ablations on held-out and out-of-distribution tasks. Although no human data was used in training, agents could learn new behaviors from a single human demonstration, retain them after the expert departed, and develop interpretable neurons encoding social information and goal states.

## Practical use

The work identifies a minimal set of training ingredients that jointly support real-time imitation, long-term recall, and cross-task generalization, offering a basis for studying cultural evolution in agents without human training data.

## Evidence and limitations

The evidence comes from simulated navigation environments used as representatives of some human skills. It does not directly generalize to real societies, the full range of human skills, or general intelligence; single human demonstrations demonstrate test-time generalization only.

[Source](https://deepmind.google/blog/learning-robust-real-time-cultural-transmission-without-human-data)
