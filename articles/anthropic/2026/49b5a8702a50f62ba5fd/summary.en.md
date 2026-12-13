---
article_id: 49b5a8702a50f62ba5fd
source_content_hash: 7d45abf66e114aeaca2b1280ebaf52ed872b56eea12a5d5252a7f85516f6a16a
source_summary_hash: a06ba9fb98e8d0ba5714916d21560e8d6c976a26d82f2a2f71b7621f6696a4c3
generated_at: '2026-12-13T12:40:13+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the first 3D structure of a vault particle found in prokaryotic cells
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:25+00:00'
  input_hash: e55493224b91114d7c795ceae25a41959c68937002ad9c9e6e626dc8d67364d5
---

# Investigating vault particles with Claude

Anthropic's biology lab, with Claude's assistance, solved the first 3D structure of a vault particle from prokaryotic cells. Claude searched ~15 billion predicted proteins for vault homologs; candidates were expressed in cell-free systems and E. coli, and size-exclusion chromatography (replacing sucrose density gradient centrifugation) cut purification from ~3 days to ~90 minutes. Cryo-EM yielded the structure of a phage-derived L05 vault: 96 copies of a single protein, ~9.5 MDa, ~54x45 nm, ~25% larger internal volume than mammalian vaults; protein fragment duplications expanded volume another ~20%, and cap regions were shown necessary for shell closure. The vault's function remains undetermined.

## Practical use

First structure and experimental methods showing vaults assemble complete particles in bacteria and phages, useful as a simplified system for studying vault evolution and assembly; it demonstrates a concrete AI-assisted structural biology workflow (Claude-assisted cryo-EM processing, first model in 34 hours), plus a suspected coenzyme A molecule inside as a functional clue.

## Evidence and limitations

Vault's biological function is undetermined and the suspected coenzyme A molecule is unconfirmed; results come from expression only in E. coli, not natural bacterial or phage hosts. Posted as a bioRxiv preprint without stated peer review; cryo-EM used hundreds of GPUs beyond typical academic resources; reported efficiency gains (90-minute purification, 34-hour modeling) are blog self-reported figures.

[Source](https://www.anthropic.com/research/investigating-vault-particles-with-claude)
