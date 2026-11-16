# Open X-Embodiment Advances Learning Across Robot Types

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-10-03

Google DeepMind and 33 academic laboratories pooled data from 22 robot types to create Open X-Embodiment, covering more than 500 skills, 150,000 tasks, and over one million episodes, and used it to train RT-1-X and RT-2-X. The official report states that RT-1-X achieved an average 50% improvement in success rate over robot-specific methods across five commonly used robots in five laboratories, while RT-2-X was three times as successful as RT-2 on emergent-skill tests and showed better understanding of spatial relationships.

## Practical use

The dataset and RT-1-X checkpoint released at the time support cross-embodiment training, transfer evaluation, and reproducible baselines, reducing the burden on individual laboratories to collect demonstrations from many robots.

## Evidence and limitations

Results come from official evaluations on selected partner tasks; the 50% figure is an average relative improvement and does not generalize to every environment. New abilities from cross-platform co-training depended on a sufficiently high-capacity architecture, and safe general-purpose deployment was not demonstrated.

[Source](https://deepmind.google/blog/scaling-up-learning-across-many-different-robot-types)
