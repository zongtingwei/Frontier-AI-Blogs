---
article_id: b54a1cb27aa55377ad5f
source_content_hash: 6cf2ee174b20ea55e4ef412e582f1b9eb6a6d8918b80b8886a10e9991d173b58
source_summary_hash: bda9b7b35e7b24d342ed863f4369d9eb2c3df7956f1844a01fd2362d3118ee84
generated_at: '2026-11-16T15:50:27+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we worked with 12 teams in a large technology company to create 22
  Data Cards
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:51+00:00'
  input_hash: 8e62c2e804d3ac1a22b306135950d77884100a70dc38a75d411d7a0d69c82dec
---

# Data Cards: Purposeful and Transparent Dataset Documentation for Responsible AI

The paper introduces Data Cards, a human-centered, structured framework for transparent ML dataset documentation covering provenance, collection and annotation methods, intended use, fairness evaluations, and implicit decisions shaping the data. Over 24 months at a large technology company, the authors worked with 12 teams to create 22 Data Cards spanning image, language, tabular, video, and audio modalities; they identified transparency needs via a 191-person MaxDiff survey, a 30-expert study, and a 9-person external focus group. The paper proposes five design principles (flexible, modular, extensible, accessible, content-agnostic), a telescopes/periscopes/microscopes layered questioning framework, the OFTEn (Origins, Factuals, Transformations, Experience, n=1) lifecycle knowledge framework, and five evaluation dimensions such as Accountability, Utility, and Quality. Two case studies show that writing a Data Card surfaced data design issues, such as why roughly 40% of perceived age range labels were unknown (30% of bounding boxes covered less than 1% of the image), and clarified gender annotation definitions.

## Practical use

Offers actionable template structures, layered questioning methods, and evaluation dimensions for organizations building dataset documentation processes; the OFTEn framework supports systematic review of documentation completeness across lifecycle stages (e.g., consent terms, privacy, fairness). The case studies illustrate how the documentation process feeds back into data quality improvements.

## Evidence and limitations

Findings come from qualitative research over 24 months at a single company plus two case studies; evidence of impact is primarily qualitative and anecdotal. The Google Docs implementation caused template fragmentation during iteration and prevented automation; card quality depends on author diligence, and quantifying real-world value requires broader industry adoption.

[Source](https://arxiv.org/pdf/2204.01075)
