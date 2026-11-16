---
article_id: 3b88e631408680364ea9
source_content_hash: 67d65673b406ef932d7e49a1544260d3eaa5907e7eab766cd167884bf328a16b
source_summary_hash: 6649b6eca5b5f6b8a47b01f691c05f5c5394dd7f6d20ae73959fa885dd0d2c84
generated_at: '2026-11-16T07:28:21+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: uncover a novel antimicrobial peptide candidate which has predicted
  activity against the pathogens
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:28:34+00:00'
  input_hash: ae535e63736bf33f0497a8bc2eb1c11d2bbe725aae3c94f8ba5531ec4946bdaf
---

# Accelerating antimicrobial peptide searches with Google Antigravity: a workflow demonstration

The blog describes how the Google Antigravity agent development platform helps biologists search for antimicrobial peptides (AMPs), with researchers setting the goal of finding candidates in Streptococcus pseudopneumoniae. The agent searches across databases, uses ProtNLM to predict protein function from amino acid sequences, and displays and annotates AlphaFold-predicted 3D structures using the built-in Biomolecular Structure Viewer. In a single interactive session, the workflow brings together searches previously fragmented across multiple tools and databases and identifies a novel peptide candidate with predicted activity against pathogens that cause respiratory infections.

## Practical use

The example shows how an agent platform supports protein function annotation, structure visualization, and candidate prioritization, offering a reference for biologists seeking to screen unannotated UniProt sequences at scale and shorten candidate selection before wet-lab experiments.

## Evidence and limitations

Evidence for the candidate peptide's structure and activity is computational only, and the blog explicitly states that wet-lab validation is still needed; the estimate of approximately 10 million annual deaths worldwide from antimicrobial resistance by 2050 is a cited projection. The example covers only a narrow sequence window and one bacterial species, making it a demonstration of platform capabilities rather than a systematic evaluation.

[Source](https://deepmind.google/blog/accelerating-antimicrobial-discovery)
