# AutoRT, SARA-RT, and RT-Trajectory Advance Robotics Research

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-01-04

AutoRT used a vision-language model to interpret scenes and an LLM to propose and select tasks. Over seven months in office buildings, it coordinated as many as 20 robots simultaneously and 52 unique robots overall, collecting 77,000 trials across 6,650 tasks, with task restrictions, joint-force limits, and human emergency shutdowns. SARA-RT used up-training to convert quadratic attention to linear complexity; its best models were 10.6% more accurate and 14% faster than RT-2. RT-Trajectory overlaid two-dimensional gripper paths on training videos and achieved 63% success on 41 unseen tasks, compared with 29% for RT-2.

## Practical use

The three systems offer distinct approaches to scaling real-world robot data collection, reducing Transformer control overhead, and reusing motion-trajectory information for generalization.

## Evidence and limitations

The data came from particular office environments under supervised safety conditions and do not establish safe autonomous household use. Speed and success results apply to the reported models and tasks, while integration of all three systems remained a future goal.

[Source](https://deepmind.google/blog/shaping-the-future-of-advanced-robotics)
