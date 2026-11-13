---
article_id: a6e9531697eed5e301ab
source_content_hash: 2563cdf41f77b60aa3b2bfc0df1c7dc0fccb4a7ff4a8527bd7681f143f892156
source_summary_hash: 856ccf1e8a1403c915a5bf30cde8d5466f101ba267edefff95161f0a3430a92f
generated_at: '2026-11-13T10:43:42+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: each Claude model was queried three times per compound and averaged
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:20+00:00'
  input_hash: 1e81583df335cec4c35d1cbed3b4d3d40ca96ca2fa44eeca74b9346ee3ce897e
---

# Making Claude a chemist

The article compares three Claude models with ChemDraw and MestReNova on 1D NMR prediction for 20 compounds: Opus 4.7 achieved a mean error of 0.079 ppm for hydrogen chemical shifts, produced carbon predictions close to MestReNova, and performed better on some peak-shape and coupling-distance tasks. In reverse structure elucidation, with up to three candidates proposed per run, all eight simpler targets recovered the correct structure across repeated runs, while the seven complex targets additionally received starting-material structure hints. Anthropic positions the results as preliminary evidence for assisting chemists' routine analysis.

## Practical use

A research reference for evaluating general-purpose models assisting NMR elucidation, covering per-peak matching error, repeated-run stability, and the extra information complex targets require, which can inform larger-scale validation.

## Evidence and limitations

Forward prediction covered only 20 compounds across four scaffold types, and reverse elucidation only 15 problems; complex problems relied on starting-material hints, and the correct structure appearing among candidates is not the same as a top-ranked hit. 2D NMR, stereochemistry, complex natural products, and multiple solvents were not evaluated, and the results cannot replace experimental confirmation.

[Source](https://www.anthropic.com/research/making-claude-a-chemist)
