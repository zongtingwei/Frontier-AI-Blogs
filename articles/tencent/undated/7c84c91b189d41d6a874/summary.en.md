---
article_id: 7c84c91b189d41d6a874
source_content_hash: 608de70d77e8702a18d6626be1cd6a93706eaf3cb5b65180961ba95b6162c65d
source_summary_hash: 6b12d7d69ea66c7dc202b33862d006471e13fb22a8301af4033226f36585de8c
generated_at: '2026-12-11T03:20:25+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: "we build our model\n     on the Hy3-A3B language backbone and the\
  \ Hy-ViT2 vision encoder"
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:21:17+00:00'
  input_hash: 494592f634d47ea35c7f3a75b08d1209f2ae14c2916c3b0c5c0df36c54b53c9f
---

# Hy-Embodied-VLM-1.0: Efficient Physical-World Agents

Tencent Robotics X and collaborators present Hy-Embodied-VLM-1.0, an embodied foundation model built on the Hy3-A3B MoE backbone (~30B total parameters, ~3B activated per token) and Hy-ViT2 native-resolution vision encoder. The team proposes an action-centric three-tier capability taxonomy (action-relevant state understanding, action-transition reasoning, and sequential/adaptive reasoning) to build pretraining, SFT, and RL data pipelines, using two-stage GRPO reinforcement learning (reasoning-guided and reward-specialized) with an intermediate rejection-sampling fine-tuning (RFT) step that synthesizes ~1M high-quality long chain-of-thought samples followed by retraining from the pretraining checkpoint. Across 38 benchmarks the model ranks first on 19 and second on 11, averaging 65.6 overall, beating Qwen3.6-A3B by 4.4 points and improving 8.4% over the previous Hy-Embodied-0.5 MoT-2B, with ~3B activated parameters approaching the prior generation's 32B-activated model; closed-loop deployment results include R2R-CE val-unseen (RGB-only) SR 57.9%, SPL 54.2%, NE 4.5m, and zero-shot MP3D object navigation SR 38.3%, SPL 11.2%.

## Practical use

Useful for its embodied-VLM capability taxonomy, verifiable-reward-driven RL/RFT self-evolution training pipeline (including task-structured rewards and a strategy merging continuous/discrete reward specialists), and systematic evaluation protocol for comparably sized models. Model and code are publicly released on GitHub and Hugging Face as a reference for building and evaluating low-activated-parameter embodied agents.

## Evidence and limitations

Comparisons cover only similarly activated-parameter models, and scores for Qwen3.6-A3B, Embodied-R1.5, and Cosmos3-Nano were re-evaluated by the authors under a unified pipeline, so they may differ from original papers; inference modes also differ across baselines (Cosmos3-Nano used non-thinking mode, Embodied-R1.5 only the Instruct configuration), and Depth-InHouse is a self-built internal benchmark. All results are static benchmarks and simulation/closed-loop navigation evaluations; the report contains no real-robot deployment or wet-lab validation.

[Source](https://raw.githubusercontent.com/Tencent-Hunyuan/HY-Embodied/master/hy_embodied_vlm_1_0_tech_report.pdf)
