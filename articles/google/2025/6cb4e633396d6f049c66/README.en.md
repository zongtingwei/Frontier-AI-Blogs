# The Search for Squawk: Agile Modeling in Bioacoustics

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/e3ab07aa3ff85947b92b89af4a707c229c306347df8466b03b0a4f84dab63638.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-09-04

This technical report introduces Agile Modeling, a system for rapidly building classifier models for passive acoustic monitoring. It combines three components: fixed acoustic embeddings pretrained on birdsong (Perch or SurfPerch) as feature extractors, vector search to quickly generate training samples, and precomputed embeddings enabling low-latency active learning loops. Three real-world case studies are described: classifying adult and juvenile calls of two endangered Hawaiian honeycreepers with call density analysis along an elevation gradient, prototyping classification of nine fish sounds in Indonesian coral reef restoration sites with soundscape comparisons across healthy/degraded/restored sites, and occupancy monitoring of three low-data bird species on Christmas Island (~268,000 hours of audio). Case-study classifiers achieved ROC-AUC of 0.826–1.000, expert review averaged 4.79 seconds per clip, and classifier development typically took under an hour; in the Hawaii experiment, vector search was about 43x faster than manual linear scanning. Simulation experiments (Hawai'i, AnuraSet, and Weldy datasets, 1,200 simulations total) showed birdsong-trained embeddings outperform general audio embeddings, the 'top 10 + quantile' active learning strategy performed robustly across data scales, and balanced search queries helped retrieve minority call types.

## Practical use

Provides reusable workflows and design guidance for acoustic monitoring practitioners in ecology and conservation: prefer bioacoustic embeddings like BirdNet v2.3, Perch, and SurfPerch; use top-k + quantile sampling when no prior information exists; use balanced search queries for species with multiple call types. The call density estimation and ROC-AUC decomposition methods can be applied directly to detecting rare signals with low labeling budgets.

## Evidence and limitations

Case-study classifier quality was derived from human-verified call density estimates rather than independent test-set metrics; coral reef sonotypes were not verified to specific vocalizing species in the field, and soundscape similarity between restored and healthy sites does not prove causation. The Hawaii study design could not separate elevation from vegetation type effects; simulations relied on densely labeled datasets as proxies for human decisions, actual human labeling behavior may differ, and the efficiency and timing figures come from the specific datasets and teams reported at the time, with applicability limited to the conditions described.

[Source](https://arxiv.org/pdf/2505.03071)
