# SIMA Technical Report: An Instructable Embodied Agent Across Multiple Simulated 3D Worlds

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/86faa74036e338cb7e96589789f77cc1a4d5157f2014009eb922ef80084fb316.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2024-10-11

Google DeepMind's SIMA report introduces an agent that follows free-form language instructions across multiple simulated 3D environments using a human-like interface: screen image observations plus language instructions in, keyboard/mouse actions out, with no access to internal game state, rewards, or other privileged information. Training environments include commercial games (Goat Simulator 3, No Man's Sky, Satisfactory, Teardown, Valheim) and research environments (Playhouse, WorldLab, ProcTHOR, and the newly built Construction Lab). Training is primarily behavior cloning, combining a pretrained SPARC image-text encoder with a Phenaki video encoder, a Transformer-XL state representation, and Classifier-Free Guidance at inference for stronger language conditioning. Evaluation spans 7 environments with 1,485 tasks and 9 skill categories, using ground-truth checks, OCR, and human review (about 5 reviewers per video). Cross-environment training improved SIMA by an average of 67% over environment-specific agents (permutation test p-values 0.0002–0.036 per environment); removing language significantly hurt performance (all p<0.001); zero-shot transfer achieved non-trivial performance in unseen environments. On a subset of No Man's Sky tasks, human expert success was 60%, SIMA 34%, and the language-free baseline 11%.

## Practical use

Provides a complete methodology for training a general embodied agent via a unified human interface (pixels plus language to keyboard/mouse actions) across real commercial games and custom research environments: data collection protocols, architecture details, an evaluation framework (ground truth, OCR, human review), and ablation design—useful as a reference for embodied/game agent research and evaluation methodology.

## Evidence and limitations

These are early results: agents mainly handle short-horizon tasks completable within about 10 seconds; quantitative evaluation covers only 7 of the 10+ environments; action log probabilities and static visual assessment do not reliably predict long-task performance; human review is subjective and 100% success may be unreachable; some pretrained encoders were fine-tuned on held-out environments, so zero-shot results may be confounded except for Goat Simulator 3. Results are limited to simulated environments and do not cover real robot deployment.

[Source](https://arxiv.org/pdf/2404.10179)
