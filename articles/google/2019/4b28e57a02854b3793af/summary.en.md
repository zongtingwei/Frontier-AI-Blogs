---
article_id: 4b28e57a02854b3793af
source_content_hash: 62634e34b979df249ae92cd442f1fd06453b280b08a6308c14319a5b59ed4472
source_summary_hash: b93e90e42a241a282fa4aa8dfd471f1c1152b1be44d191de90130891772953c6
generated_at: '2026-11-16T11:11:53+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: PBT models were able to achieve higher precision by reducing false
  positives by 24%
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:11:53+00:00'
  input_hash: 87a28f15a70ac2efba95210fcd0399937161d3e6b34bf36526b8d647b141975d
---

# Using Evolutionary Selection to Train Neural Networks for Self-Driving Cars

Waymo and DeepMind applied Population Based Training (PBT) to self-driving models: networks compete periodically, and weaker members are replaced by descendants that inherit stronger networks' full states with slightly mutated hyperparameters, avoiding training from scratch, while niches and fitness sharing help preserve diversity. In an experiment on a region proposal network for pedestrians, bicyclists, and motorcyclists, PBT reduced false positives by 24% relative to a hand-tuned model while maintaining high recall. Its discovered hyperparameter schedule outperformed Waymo's previous network with half the training time and resources, and PBT used half the computational resources of random parallel search overall.

## Practical use

It offers reusable ideas for optimizing complex metrics under high-recall constraints, reducing manual tuning, and automating hyperparameter search, while highlighting separate validation and evaluation sets and frequent assessment.

## Evidence and limitations

The results came from the collaborators' reported experiment on a specific perception network and do not establish whole-vehicle self-driving safety or on-road performance. Frequent competition required evaluation every 15 minutes using hundreds of distributed machines, and the resource findings may not transfer to other tasks.

[Source](https://deepmind.google/blog/how-evolutionary-selection-can-train-more-capable-self-driving-cars)
