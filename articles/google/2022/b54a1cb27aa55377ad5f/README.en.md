# Data Cards: Purposeful and Transparent Dataset Documentation for Responsible AI

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/ffe747c69935602e9a721480310f0ab8d70a590e4f7fc9ab3edaa2ab10b18118.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2022-04-03

The paper introduces Data Cards, a human-centered, structured framework for transparent ML dataset documentation covering provenance, collection and annotation methods, intended use, fairness evaluations, and implicit decisions shaping the data. Over 24 months at a large technology company, the authors worked with 12 teams to create 22 Data Cards spanning image, language, tabular, video, and audio modalities; they identified transparency needs via a 191-person MaxDiff survey, a 30-expert study, and a 9-person external focus group. The paper proposes five design principles (flexible, modular, extensible, accessible, content-agnostic), a telescopes/periscopes/microscopes layered questioning framework, the OFTEn (Origins, Factuals, Transformations, Experience, n=1) lifecycle knowledge framework, and five evaluation dimensions such as Accountability, Utility, and Quality. Two case studies show that writing a Data Card surfaced data design issues, such as why roughly 40% of perceived age range labels were unknown (30% of bounding boxes covered less than 1% of the image), and clarified gender annotation definitions.

## Practical use

Offers actionable template structures, layered questioning methods, and evaluation dimensions for organizations building dataset documentation processes; the OFTEn framework supports systematic review of documentation completeness across lifecycle stages (e.g., consent terms, privacy, fairness). The case studies illustrate how the documentation process feeds back into data quality improvements.

## Evidence and limitations

Findings come from qualitative research over 24 months at a single company plus two case studies; evidence of impact is primarily qualitative and anecdotal. The Google Docs implementation caused template fragmentation during iteration and prevented automation; card quality depends on author diligence, and quantifying real-world value requires broader industry adoption.

[Source](https://arxiv.org/pdf/2204.01075)
