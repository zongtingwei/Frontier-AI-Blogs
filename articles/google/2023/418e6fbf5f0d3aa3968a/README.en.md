# I/O FLIP Demonstrates How to Build a Generative AI Card Game

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-05-10

I/O FLIP was an AI-designed card game released for Google I/O 2023. Players selected a class and special power, chose three favorites from a generated deck of 12 cards, and competed in best-of-three matches for the longest leaderboard winning streak. Using Google's own character designs, the team created thousands of images with Muse and DreamBooth and pre-generated hundreds of thousands of descriptions with the PaLM API, then built the interface and mechanics with Flutter, Dart, Firebase, and Google Cloud and released the source code.

## Practical use

It provides a reference for combining pre-generated text, personalized image assets, and game engineering, with open-source code available for studying the architecture and gameplay implementation.

## Evidence and limitations

The cards combined pre-generated text and images rather than generating assets live from arbitrary prompts. As a demonstration-project description, the article does not evaluate generation quality, safety, or player experience.

[Source](https://blog.google/innovation-and-ai/products/google-card-game-io-flip-ai)
