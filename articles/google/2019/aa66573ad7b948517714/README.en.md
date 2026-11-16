# Using WaveNet Technology to Reconstruct the Original Voices of People with Speech Impairments

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-12-18

The blog describes DeepMind's collaboration with Google on Project Euphonia. Using about 30 minutes of high-quality recordings from Tim Shaw's NFL career, the team applied WaveNet and sample-efficient adaptive text-to-speech fine-tuning, then combined WaveRNN with Tacotron. After six months of development, the system read his letter to his younger self in his former voice, allowing him and his family to hear it again after years; this was an early proof of concept.

## Practical use

It illustrates an implementation path for personalized speech synthesis with limited data, spanning general pretraining, target-speaker fine-tuning, and more efficient synthesis, and provides a case study for assistive communication research.

## Evidence and limitations

The result came from a single case. The synthetic voice still lacked the expressiveness, quirks, and controllability of a real voice; no clinical communication improvement was reported, and it had not yet been integrated into speech-generation devices or made widely available.

[Source](https://deepmind.google/blog/using-wavenet-technology-to-reunite-speech-impaired-users-with-their-original-voices)
