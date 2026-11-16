---
article_id: 1095d68122e20beee11d
source_content_hash: a1ebbc6b945cfdd7367b5e95c0aaff38577178766d467fde75d0bdff1977ccab
source_summary_hash: 2994cd5da899d037e989290588f63211cd6f253657bb49d08f38c3dbc007494d
generated_at: '2026-11-16T15:50:19+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: far greater accuracy on protein-ligand interactions than state of the
  art docking tools
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:39+00:00'
  input_hash: 99fed00cc1b37d1e43b374e81abac8b43eb7da4c9b5c7b3534bd7f2cfb13c8ce
---

# Performance and structural coverage of the latest, in-development AlphaFold model

A technical report (October 31, 2023) from Google DeepMind and Isomorphic Labs describes AlphaFold-latest, an in-development next-generation model that jointly predicts structures of complexes containing proteins, nucleic acids, small-molecule ligands, ions, and modified residues from polymer sequences and ligand SMILES, outputting 3D coordinates with multi-level confidence. On the PoseBusters benchmark (428 ligand targets), ligand docking success (RMSD<2Å) was 73.6%, above Vina using ground-truth protein coordinates (52.3%) and DiffDock (37.9%). On a low-homology PDB evaluation set, protein-protein interface accuracy (DockQ>0.23) was 78.1% (up 9.2 points over AlphaFold 2.3), antibody-protein interfaces 51.5% (up 30.3 points), and protein-DNA interface iLDDT was 61.0 for complexes up to 1000 residues, exceeding RoseTTAFold2NA; RNA single-chain prediction beat automated methods but trailed the human-assisted CASP15 best entrant AIchemy_RNA2. Training used PDB structures through 2021-09-30, with evaluation on PDB entries released 2022-05-01 to 2023-01-12 after low-homology filtering and clustering.

## Practical use

Provides quantitative performance figures and confidence calibration methods for third-generation AlphaFold on ligand docking, antibody-antigen complexes, protein-nucleic-acid interfaces, and covalent modifications such as glycosylation—useful baselines for comparing structure prediction tools, designing evaluations, and interpreting the model's capability boundaries.

## Evidence and limitations

It is a results-only progress report on a model still in development with no released version; the ligand benchmark used a separately trained model with an earlier training cutoff (2019-09-30), and baselines like Vina and DiffDock were given ground-truth protein coordinates and pocket information, making conditions unequal. Accuracy drops on large protein-DNA and protein-RNA complexes (iLDDT 31.2 and 26.5), and results are purely computational with no wet-lab or clinical validation.

[Source](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/a-glimpse-of-the-next-generation-of-alphafold/alphafold_latest_oct2023.pdf)
