# Spam detection in the physical world

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-04-01

OpenAI's blog describes a Spam-can detection system trained entirely in simulation and deployed on a physical robotic arm. Using domain randomization—randomly varying colors, textures, lighting, and camera settings in simulation—the team generated diverse enough data for a VGG16-based neural network to predict the exact 3D position of Spam cans in real images. In the real environment, the network can detect Spam cans placed randomly among unseen distractor objects.

## Practical use

Shows a concrete method for sim-to-real transfer via domain randomization in cluttered scenes, directly useful as a reproducible reference for readers training robot perception systems on simulated data.

## Evidence and limitations

The task covers only a single object (the YCB dataset Spam model), so scope is narrow; the blog reports no quantitative detection accuracy or success-rate figures, and extending to detecting phishing is only listed as future work with no results.

[Source](https://openai.com/index/spam-detection-in-the-physical-world)
