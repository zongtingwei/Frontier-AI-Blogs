# Learning to Navigate in Cities Without a Map

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/4f26352e1255e6ac7b111127cfc3b8c4d7331d96568e411331f8b11b4584713a.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2019-01-10

The report introduces StreetLearn, an interactive navigation environment built on Google Street View, and the courier task: agents navigate Street View graphs of New York (5 areas), London, and Paris using only RGB images and relative distance descriptions based on 644 fixed landmarks, with areas of 7,000 to 65,500 nodes covering up to 5 km. Three architectures are proposed: the GoalNav baseline (convolutional encoder plus policy LSTM), CityNav (adding a goal LSTM and an orientation-prediction auxiliary task), and MultiCityNav (a per-city locale-specific goal LSTM). Training uses IMPALA with curriculum learning (goal distance expanded from 500 m to 3.5/5 km) and early rewards within 200 m. CityNav outperforms GoalNav; steps to reach a goal grow roughly linearly with straight-line distance; generalization to held-out areas degrades as held-out area size increases (38% failure rate on the coarse grid); and in multi-city transfer, pretraining on 4 areas and training only a new goal LSTM approaches the performance of joint training.

## Practical use

Useful for understanding how to scale deep RL navigation from maze scale to real city scale, including scalable landmark-based goal representations, curriculum learning and sparse-reward handling, and modular architectures for fast cross-city transfer; the report details environment construction, hyperparameters, and ablations, making it a good baseline reference for large-scale visual navigation research.

## Evidence and limitations

The environment uses static street-view panoramas with no dynamic elements, a discrete jump action space between panoramas, and fixed street topology; transfer is not zero-shot and requires training a locale-specific pathway for new cities, and generalization was tested only on city areas traversed during training but not sampled as goals. All results are the report authors' RL training and evaluations in specific street-view areas and do not represent real robot navigation performance.

[Source](https://arxiv.org/pdf/1804.00168)
