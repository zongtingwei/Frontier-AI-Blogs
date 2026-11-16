# Introducing SynthID Bio

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-30

DeepMind introduced SynthID Bio, a watermarking technique for synthetic biology that subtly guides amino acid selection in protein sequences and fine-tunes the diffusion network weights behind AlphaFold 3-predicted 3D structures, so watermarks can be detected both from digital models and from synthesized physical proteins. In wet-lab experiments, protein binders designed with AlphaProteo and a watermarked ProteinMPNN matched the unwatermarked versions in hit rate, binding affinity, and sequence diversity across three targets (VEGF-A, SARS-CoV-2 spike RBD, and PD-L1), while structural watermarks preserved prediction accuracy with near-complete detectability. The team also partnered with the Hie lab at Stanford and the Arc Institute to integrate watermarking into Evo 2; bacteriophage genomes designed with it were confirmed functional in early bacterial culture experiments.

## Practical use

Shows how verifiable watermarks can be embedded in AI-generated protein sequences and structures without harming biological function, with applications in DNA synthesis screening and submission checks for public databases such as PDB, UniProt, and GenBank; the code, in vitro data, and model weights will be open-sourced for research reuse.

## Evidence and limitations

The reported results are company-generated wet-lab validations (three targets, 7PPA examples) and remain proof of concept; robustness against deliberate tampering is an unresolved key challenge, and details of the Evo 2 phage watermark await future technical papers.

[Source](https://deepmind.google/blog/introducing-synthid-bio)
