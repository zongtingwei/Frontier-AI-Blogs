---
article_id: 2421dd4f951d00436620
source_content_hash: 7b73c9315546ff0aa5dd7757467dee1c0ee19998c452ff7e3b99d60db1cc0315
source_summary_hash: 0cc1917f42445b57824ffa7f2346d58e0230203971f4321f15e9a2b4456e11cf
generated_at: '2026-11-16T11:12:16+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Agents are systems that would adapt their policy if their actions influenced
  the world
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:16+00:00'
  input_hash: c21484e8134a35645510f2feceea6ba0f0e527b339e688aa22596cf5a359e7e9
---

# Discovering Agents in Systems Through Causal Discovery

Discovering Agents introduces the first formal causal definition of agency: agents adapt their policies when the way their actions influence the world changes. Using a mouse seeking cheese on an icy floor as an example, the paper presents algorithms for discovering a mechanised causal graph from interventional data, converting it into a game graph and causal influence diagram, and translating back under additional assumptions. These procedures support identifying agents and analyzing their incentives.

## Practical use

The tools can help check whether causal influence diagrams match training setups before training, adding experimental grounding to analyses of agent incentives and safety properties and helping correct causal modeling errors.

## Evidence and limitations

The approach depends on interventional experiments and causal discovery, and Algorithm 3 requires additional assumptions. The blog demonstrates improved analysis of example systems rather than universal validation across real-world or AGI systems.

[Source](https://deepmind.google/blog/discovering-when-an-agent-is-present-in-a-system)
