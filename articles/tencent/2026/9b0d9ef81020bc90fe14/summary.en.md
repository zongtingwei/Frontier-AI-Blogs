---
article_id: 9b0d9ef81020bc90fe14
source_content_hash: 499b1a72a1db8343f09d05eb3aa2b9fcf9d58bad69a4f2f45f4178566f219c6d
source_summary_hash: fb8267722339ed68169bad3242e4586b01f64b8bb3a63545df59d65e207e42a0
generated_at: '2026-12-29T00:53:36+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: HyDeNovo-1.0 is a general-purpose model for biomolecular design that
  jointly generates protein sequences
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-29T00:54:24+00:00'
  input_hash: a7387aeac6d11841176e232efa268afdb99ce0b0620ffb0646f8eb1d9942408e
---

# HyDeNovo-1.0 Technical Report

Tencent Hunyuan Hyra team's HyDeNovo-1.0 is a biomolecular design model that jointly generates protein sequences and all-atom structures. It uses a Bio-VA-VAE tokenizer encoding each residue as a Cα coordinate plus a 32-dimensional vector (147 molecule types), with a 213.8M-parameter flow model inside a 471.0M-parameter generator, trained via flow-matching pretraining, Flow-DPO preference alignment, and multimodal preference training (MPT; 1,297 pairs, 126 tasks). In AF3-scored evaluation of 33,600 designs (200 attempts per condition), 167/168 conditions had at least one pass; all 24 protein targets were covered, with pass rates of 32.0% for backbone and 29.2% for all-atom inputs, 30.8% for ligands under strict criteria (77/77 targets), 15.0% for M-CSA catalytic motifs, and only 2-3% for DNA double strands. MPT reduced the all-alpha monomer fraction from 77.1% to 48.4% and total passes from 149 to 135.

## Practical use

Details the residue representation and Flow-DPO preference training method for joint sequence-structure generation, plus large-scale AF3 benchmark data (pass rates, cluster yields, ~15.9 s per design). Ablations on MPT's effects on fold diversity and catalytic-motif pass rates, and on extended alignment causing chain breakage, are useful for candidate selection and training schedules in protein design workflows.

## Evidence and limitations

All results are computational evaluations using AF3 and other predictor scores; binding, selectivity, and catalytic activity are unverified experimentally, and AF3's involvement in preference labeling partially reflects the training objective. DNA results cover only 3 targets and are descriptive; comparisons with some methods used different sampling depths and compute (speed not directly comparable); the model has no native support for head-to-tail covalent closure of cyclic peptides.

[Source](https://raw.githubusercontent.com/Tencent-Hunyuan/Hyra-results/main/AI4Science/hydenovo/HyDeNovo_Technical_Report.pdf)
