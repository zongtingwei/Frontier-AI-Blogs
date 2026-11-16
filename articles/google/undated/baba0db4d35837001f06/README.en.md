# Data Cards: Purposeful and Transparent Documentation for Responsible AI

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/a3659a8ef0831f50ef3dbde8ea6872d6b42f43b0ed0406fdeea39e885d21b4ef.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

A NeurIPS 2021 position paper by Google Research authors proposing Data Cards, a structured framework for documenting datasets across their lifecycle, covering provenance, collection and annotation methods, intended uses, fairness evaluation, and related decisions. Based on roughly 24 months of internal and external research (focus groups, workshops, surveys), it distinguishes Producer, Agent, and User stakeholders and proposes design principles of flexibility, modularity, extensibility, accessibility, and content-agnosticism, with content organized into blocks, rows, and sections presented shallow-to-deep across columns. Two case studies illustrate practice: a computer-vision fairness dataset built on Open Images (~100,000 bounding boxes, 30,000 images, annotated with perceived gender and age band), where the Data Card surfaced annotation-criteria disagreements among experts, and a Wikipedia-derived translation dataset spanning multiple geographies (138 instances, English to Spanish/German, for evaluating gender accuracy in long-text translation), which took about 20 hours to write and led the team to agree on a definition of the "perceived gender" label. The report finds writing Data Cards concurrently with dataset creation more effective than retroactively, and acknowledges limitations of using Google Docs as the template.

## Practical use

Shows how to design dataset transparency documentation: the design principles, the Producer/Agent/User stakeholder taxonomy, and the three-column layered information structure can be applied directly when planning ML dataset documentation templates and writing processes. The two complete Data Card examples in the appendix (the MIAP visual fairness dataset and Translated Wikipedia Biographies) serve as concrete reference templates.

## Evidence and limitations

This is a position paper based on two Google-internal case studies, so conclusions are the authors' organizational observations rather than systematic empirical evaluation. The Google Docs template has self-reported shortcomings (fragmented fields, no automation), and the recommendation to write Data Cards at dataset design time is an experiential suggestion whose quantified value awaits broader industry adoption.

[Source](https://www.datacentricai.org/neurips21/papers/112_CameraReady_Data_Cards.pdf)
