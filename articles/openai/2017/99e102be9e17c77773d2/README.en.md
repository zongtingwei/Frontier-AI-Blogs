# Spam Detection in the Physical World

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-04-01

Using detection of physical Spam lunch meat cans as an example, the article describes training a vision model solely on simulated images and deploying it on a real robot. By randomly varying scene colors, textures, lighting, and camera settings, a VGG16-based network learns to predict the cans' 3D positions. The authors report the model detects targets in real images even with distractors, randomly placed and unseen during training, in the surroundings.

## Practical use

A domain randomization case for building robot vision training data cheaply, showing how simulated scene diversity can support object localization in cluttered real scenes.

## Evidence and limitations

Spam here refers to physical cans, not email spam detection results. The article provides no localization errors, success rates, or validation across broad object categories.

[Source](https://openai.com/index/spam-detection-in-the-physical-world)
