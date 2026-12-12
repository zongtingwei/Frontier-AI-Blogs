---
article_id: 7ca95df875c0ffa18ab1
source_content_hash: 9d7c568c587220577b0c07a16455e500e85927d73282225f186a95bba9b28f38
source_summary_hash: 6be9efcfb416973c24750327e7b5abb5a61d5edec4a480cd7365346a03182329
generated_at: '2026-12-12T02:41:39+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: These results show that our models could help grid operators by studying
  thousands of possible scenarios
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-12T02:41:39+00:00'
  input_hash: 19aa72e67ed5be5566a214411b58daa543e84cd2851f5fad78179987d90006dd
---

# CANOS-PST and CANOS-Switch Use Millisecond-Scale Computation to Relieve Grid Congestion

DeepMind introduced two physics-constrained models that combine graph neural networks with an embedded differentiable power-flow solver to predict phase-shifting transformer settings and substation switch states, respectively. In synthetic tests based on realistic U.S. transmission networks and ARPA-E data, CANOS-PST reduced total line overloads by 31%, matching a traditional optimizer while running two to three orders of magnitude faster. CANOS-Switch reduced overloads by 21%, exceeding a fast approximate solver's 10% and approaching a slower accurate optimizer's 20%.

## Practical use

The methods provide a research reference for rapidly screening large numbers of power-flow-control and topology options and for assessing whether congestion would limit proposed renewable-energy projects.

## Evidence and limitations

The results come only from simulations on synthetic networks and do not demonstrate live operational benefits or realized cost or clean-energy improvements. The models control equipment separately; deployment would require joint-control extensions, expert evaluation, rigorous offline testing, and comparisons with live operations.

[Source](https://deepmind.google/blog/canos-pst-and-canos-switch-easing-power-grid-congestion)
