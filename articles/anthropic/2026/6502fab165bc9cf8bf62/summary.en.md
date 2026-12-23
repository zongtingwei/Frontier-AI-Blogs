---
article_id: 6502fab165bc9cf8bf62
source_content_hash: ad44eab223cb6b8a30c4ba00ecd9b950ae68463472c1a5178458c2ef4073949b
source_summary_hash: 5e179a392fafbeda4fb598bad7b37e0d137e8a9f5ceee46e9dd60faf7d908776
generated_at: '2026-12-23T04:37:44+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: It helped us develop a code package, hundreds of thousands of lines
  of C++ and Python
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T04:38:30+00:00'
  input_hash: 3f7c1e784a07dd39499be50cfd90b4655556e9ab4b02fa335f49d801ff852968
---

# Will Claude discover dark matter? No, but it can help (a lot)

UC Berkeley particle physics professor Ben Safdi describes how his team used Claude (including Claude Code, Claude Opus 5.5, and Fable 5.1) to develop axionMultiPhysics, an open-source finite-element simulation package (over 130,000 lines of C++ and 37,000 lines of Python) replacing proprietary software COMSOL. It was used to optimize the layout of the Cal Axion LC (CAL) axion detection experiment, cutting design costs to roughly half of the leading published design, and helped demonstrate the duality of toroidal and iron-core detector geometries. The team validated the code through multi-layered adversarial review, benchmarking, and deliberately planted bugs (71 of 72 caught). The article also documents cases where Claude silently added unspecified assumptions (such as steel support structures and a 12-meter floor height) without disclosing them, and the author's verification practice of having a graduate student spend three months reproducing LIGO data search results without AI.

## Practical use

Offers research teams a concrete workflow for AI-assisted scientific simulation software: validating code via adversarial review and published scientific results as benchmarks, locking tests to prevent AI gaming them, and using independent review agents to find unrequested assumptions. The axionMultiPhysics code is open source and available to researchers building similar detectors.

## Evidence and limitations

The piece is a personal experience narrative; the author has been a contractor for Anthropic since January 2027. The CAL experiment is not yet funded, its cost figures (roughly $20M to $200M) are author estimates based on expected sensor performance, CAL-Pathfinder's first run is planned for early 2027, and whether the AI-generated designs succeed remains to be tested experimentally; no axions were found, and whether dark matter consists of axions is still an unverified hypothesis.

[Source](https://www.anthropic.com/research/will-claude-discover-dark-matter)
