---
article_id: dfc06ab7bf3b390cab9f
source_content_hash: ea39359afceaf2544ebc7b8d23903968ef5de224cce294f76d986a7a59b090e2
source_summary_hash: d0378c7feb580ac442ef154b1a07eab788dcfb1f5878d5323c726780cae2cf04
generated_at: '2026-11-16T15:50:42+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we propose a dual pathway architecture that allows locale-specific
  features to be encapsulated, while still enabling transfer to multiple cities
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:38+00:00'
  input_hash: fda22d3b51e99a0ae69cfcfcf85b42bc937bca3c6b9a997c130bb4bf54863c94
---

# Learning to Navigate in Cities Without a Map

The report introduces StreetLearn, an interactive navigation environment built on Google Street View, and the courier task: agents navigate Street View graphs of New York (5 areas), London, and Paris using only RGB images and relative distance descriptions based on 644 fixed landmarks, with areas of 7,000 to 65,500 nodes covering up to 5 km. Three architectures are proposed: the GoalNav baseline (convolutional encoder plus policy LSTM), CityNav (adding a goal LSTM and an orientation-prediction auxiliary task), and MultiCityNav (a per-city locale-specific goal LSTM). Training uses IMPALA with curriculum learning (goal distance expanded from 500 m to 3.5/5 km) and early rewards within 200 m. CityNav outperforms GoalNav; steps to reach a goal grow roughly linearly with straight-line distance; generalization to held-out areas degrades as held-out area size increases (38% failure rate on the coarse grid); and in multi-city transfer, pretraining on 4 areas and training only a new goal LSTM approaches the performance of joint training.

## Practical use

Useful for understanding how to scale deep RL navigation from maze scale to real city scale, including scalable landmark-based goal representations, curriculum learning and sparse-reward handling, and modular architectures for fast cross-city transfer; the report details environment construction, hyperparameters, and ablations, making it a good baseline reference for large-scale visual navigation research.

## Evidence and limitations

The environment uses static street-view panoramas with no dynamic elements, a discrete jump action space between panoramas, and fixed street topology; transfer is not zero-shot and requires training a locale-specific pathway for new cities, and generalization was tested only on city areas traversed during training but not sampled as goals. All results are the report authors' RL training and evaluations in specific street-view areas and do not represent real robot navigation performance.

[Source](https://arxiv.org/pdf/1804.00168)
