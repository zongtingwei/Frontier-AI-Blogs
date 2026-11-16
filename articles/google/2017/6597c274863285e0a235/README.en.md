# Researchers use TensorFlow to identify bird calls around a New Zealand sanctuary

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-11-30

The blog describes a research team analyzing tens of thousands of recordings collected over three years at 50 locations around New Zealand’s Zealandia sanctuary to understand the activity of Hihi, Tīeke and Kākāriki. The system divides recordings into minute-long segments and converts them into spectrograms, processes subsecond chunks with a convolutional neural network, and links those chunks with a recurrent neural network to continuously predict bird presence; repeated testing, verification and retraining address limited labels, environmental noise and overlapping calls.

## Practical use

The workflow offers a methodological reference for passive acoustic monitoring, from recordings and spectrograms to temporal predictions, helping organize species-presence records and inform where conservation efforts might be directed.

## Evidence and limitations

The article reports no identification accuracy, independent test set or population-estimation error; the results remain preliminary, and conservation organizations were only exploring applications at the time, without demonstrated conservation outcomes or generalization across projects.

[Source](https://blog.google/innovation-and-ai/technology/ai/machine-learning-gives-environmentalists-something-tweet-about)
