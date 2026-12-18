# MuseNet

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-04-25

MuseNet is a Sparse Transformer (72 layers, 24 attention heads, 4096-token context) using GPT-2-style unsupervised next-token prediction to learn harmony, rhythm, and style from hundreds of thousands of MIDI files. It can generate pieces up to 4 minutes long with 10 instruments, blending styles from country to Mozart and the Beatles. Training data came from ClassicalArchives, BitMidi donations, and the MAESTRO dataset, with augmentation via transposition, volume changes, and mixup, plus an inner critic to filter generated samples; at the time, a simple mode played pre-generated samples and an advanced mode let users interact directly with the model.

## Practical use

Useful for understanding long-context music generation with Sparse Transformers, including composer/instrument conditional tokens, MIDI encoding schemes (chordwise, byte pair encoding), embedding designs, and data augmentation techniques—applicable to music generation research or evaluating long-range structural ability.

## Evidence and limitations

Published in 2019, the model and online demo reflect that era and may not be accessible or functional today. Requested instruments are only soft preferences, uncommon style-instrument combinations (e.g., Chopin with bass and drums) generate poorly, and the post offers no reproducible evaluation data.

[Source](https://openai.com/index/musenet)
