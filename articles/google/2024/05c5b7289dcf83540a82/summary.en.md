---
article_id: 05c5b7289dcf83540a82
source_content_hash: f806359acf0e2e4f35602f0ec72510ad65aba185dad932e7debe3931902d1308
source_summary_hash: 4153b70136da3552fde94aa5f26987d5ee56bd116e86659a14d6bd0ce73e144b
generated_at: '2026-11-16T15:50:05+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Our goal is to develop an instructable agent that can accomplish
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:47+00:00'
  input_hash: 452753411fc0f6ab408bd5a3695e551600e99c26adb8871b1b4b01a79cbf99d6
---

# SIMA Technical Report: An Instructable Embodied Agent Across Multiple Simulated 3D Worlds

Google DeepMind's SIMA report introduces an agent that follows free-form language instructions across multiple simulated 3D environments using a human-like interface: screen image observations plus language instructions in, keyboard/mouse actions out, with no access to internal game state, rewards, or other privileged information. Training environments include commercial games (Goat Simulator 3, No Man's Sky, Satisfactory, Teardown, Valheim) and research environments (Playhouse, WorldLab, ProcTHOR, and the newly built Construction Lab). Training is primarily behavior cloning, combining a pretrained SPARC image-text encoder with a Phenaki video encoder, a Transformer-XL state representation, and Classifier-Free Guidance at inference for stronger language conditioning. Evaluation spans 7 environments with 1,485 tasks and 9 skill categories, using ground-truth checks, OCR, and human review (about 5 reviewers per video). Cross-environment training improved SIMA by an average of 67% over environment-specific agents (permutation test p-values 0.0002–0.036 per environment); removing language significantly hurt performance (all p<0.001); zero-shot transfer achieved non-trivial performance in unseen environments. On a subset of No Man's Sky tasks, human expert success was 60%, SIMA 34%, and the language-free baseline 11%.

## Practical use

Provides a complete methodology for training a general embodied agent via a unified human interface (pixels plus language to keyboard/mouse actions) across real commercial games and custom research environments: data collection protocols, architecture details, an evaluation framework (ground truth, OCR, human review), and ablation design—useful as a reference for embodied/game agent research and evaluation methodology.

## Evidence and limitations

These are early results: agents mainly handle short-horizon tasks completable within about 10 seconds; quantitative evaluation covers only 7 of the 10+ environments; action log probabilities and static visual assessment do not reliably predict long-task performance; human review is subjective and 100% success may be unreachable; some pretrained encoders were fine-tuned on held-out environments, so zero-shot results may be confounded except for Goat Simulator 3. Results are limited to simulated environments and do not cover real robot deployment.

[Source](https://arxiv.org/pdf/2404.10179)
