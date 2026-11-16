# Searching Kepler Data with Machine Learning to Discover Two Exoplanets

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-12-14

The blog described researchers training a TensorFlow model on more than 15,000 labeled Kepler signals to distinguish planets from signals caused by sources such as starspots and binary stars, achieving 96% classification accuracy on previously unseen test signals. The team then searched 670 stars already known to host at least two exoplanets and reported discovering Kepler 80g and Kepler 90i; the latter made Kepler 90 the first known eight-planet system outside our own at the time.

## Practical use

Illustrates a workflow from labeled-signal classification to searching a restricted stellar sample, providing a methodological reference for screening candidate signals in large astronomical datasets.

## Evidence and limitations

The 96% figure is test-signal classification accuracy, not a new-planet discovery rate. The actual search was limited to 670 known multiplanet host stars, and the article does not detail the test-set composition or the procedures used to validate the new planets.

[Source](https://blog.google/innovation-and-ai/products/hunting-planets-machine-learning)
