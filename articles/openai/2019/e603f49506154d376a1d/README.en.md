# MuseNet

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-04-25

The article introduces MuseNet, which learns musical patterns by predicting the next token in large collections of MIDI files and can generate four-minute pieces with up to ten instruments while blending different musical styles. The model uses a 72-layer network with a 4096-token context, controls generation via composer and instrumentation tokens, and incorporates structural information such as timing, chords, and piece position. It also covers data augmentation, sample curation, and the simple and advanced modes of the demo interface at the time.

## Practical use

Serves as a technical reference for symbolic music generation, covering MIDI encoding, style conditioning, structural embeddings, and data augmentation, and can inspire style experimentation in music creation.

## Evidence and limitations

Specified instruments are only probabilistic guidance and may not be strictly followed; uncommon style and instrumentation combinations perform worse, and the showcased samples do not constitute a systematic evaluation of musical quality.

[Source](https://openai.com/index/musenet)
