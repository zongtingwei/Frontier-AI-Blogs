---
article_id: 08aa8115cb5d9c892099
source_content_hash: ec729ca402c8ce7c9bb09f3f7c424cc1e411ae716154d7f8e4cbe05f64c30675
source_summary_hash: 3b92414d3bfdef96141abea6cb199478e9718742e08c613e68c10a614c82880d
generated_at: '2026-11-16T07:28:05+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: our watermarked designs matched the hit rate, binding affinity, and
  natural sequence diversity
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:28:35+00:00'
  input_hash: 0368f951ee0641c27c8abc6077655b6f82ef620584f4fc5b901a73dec8675841
---

# Introducing SynthID Bio

DeepMind introduced SynthID Bio, a watermarking technique for synthetic biology that subtly guides amino acid selection in protein sequences and fine-tunes the diffusion network weights behind AlphaFold 3-predicted 3D structures, so watermarks can be detected both from digital models and from synthesized physical proteins. In wet-lab experiments, protein binders designed with AlphaProteo and a watermarked ProteinMPNN matched the unwatermarked versions in hit rate, binding affinity, and sequence diversity across three targets (VEGF-A, SARS-CoV-2 spike RBD, and PD-L1), while structural watermarks preserved prediction accuracy with near-complete detectability. The team also partnered with the Hie lab at Stanford and the Arc Institute to integrate watermarking into Evo 2; bacteriophage genomes designed with it were confirmed functional in early bacterial culture experiments.

## Practical use

Shows how verifiable watermarks can be embedded in AI-generated protein sequences and structures without harming biological function, with applications in DNA synthesis screening and submission checks for public databases such as PDB, UniProt, and GenBank; the code, in vitro data, and model weights will be open-sourced for research reuse.

## Evidence and limitations

The reported results are company-generated wet-lab validations (three targets, 7PPA examples) and remain proof of concept; robustness against deliberate tampering is an unresolved key challenge, and details of the Evo 2 phage watermark await future technical papers.

[Source](https://deepmind.google/blog/introducing-synthid-bio)
