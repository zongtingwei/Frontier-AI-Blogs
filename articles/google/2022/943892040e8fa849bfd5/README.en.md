# PacBio Revio integrates DeepConsensus to improve genome sequencing data processing

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-10-26

The blog describes PacBio's direct integration of Google Health's DeepConsensus into the Revio sequencing system to improve genome assembly and genetic variant identification. The method adapts Transformer, originally developed primarily for language understanding, to process PacBio data that encodes DNA sequences through fluorescence, reducing the effects of sequencing noise in complex backgrounds. Google reported that an earlier research demonstration reduced sequencing errors by 42%; over the following year, the collaboration made DeepConsensus more than 500 times faster than its initial release and further increased the error reduction to 59%.

## Practical use

This provides a case study of integrating models with instruments in long-read sequencing research, illustrating how deep learning can improve sequence quality and how a research prototype can be accelerated for on-instrument execution.

## Evidence and limitations

The speed and error reductions are official reports; the blog does not detail the test data, hardware conditions or error-rate comparison baselines. Improvements in sequencing quality and variant identification do not establish clinical diagnostic benefits or treatment efficacy.

[Source](https://blog.google/innovation-and-ai/products/a-new-genome-sequencing-tool-powered-with-our-technology)
