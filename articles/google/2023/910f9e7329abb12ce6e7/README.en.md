# RT-2 Transfers Vision-Language Knowledge into Robotic Actions

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-07-28

RT-2 is a Transformer-based vision-language-action model trained on web text and images that can directly output robotic actions, combining high-level reasoning and low-level manipulation in one model. The blog says a small amount of robot training data enables it to transfer vision-language concepts to untrained tasks, such as recognizing and discarding trash. Across more than 6,000 robotic trials, RT-2 matched RT-1 on seen tasks and improved performance on unseen scenarios from RT-1’s 32% to 62%.

## Practical use

Demonstrates a way to use web vision-language pretraining to reduce task-by-task robot training, while its seen-versus-unseen comparison offers a reference for generalization evaluation.

## Evidence and limitations

The results come from the development team’s robotic trials, and this post does not detail task composition, environmental variation, or failure cases. The 62% and 32% figures apply to that test setup and do not establish general-purpose capability in human-centered environments.

[Source](https://blog.google/innovation-and-ai/products/google-deepmind-rt2-robotics-vla-model)
