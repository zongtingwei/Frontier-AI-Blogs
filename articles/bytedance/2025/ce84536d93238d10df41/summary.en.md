---
article_id: ce84536d93238d10df41
source_content_hash: 7cacab14ae7fa023f89dd9d3d1fc2befbe479d5ebce0a308312d456c068ee1a2
source_summary_hash: dae97b1cc7d283b1203648d2c89dbe63619af9dc9c53288424ac2c10cf22525d
generated_at: '2026-12-16T04:07:53+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: an end-to-end SI model that delivers high-fidelity, ultra-low-latency
  speech-to-
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:08:51+00:00'
  input_hash: 9dd71e31be6885d549bc63dcc4ec3e645ac024d33b54a4ab46eec06eef8dc974
---

# Seed LiveInterpret 2.0: End-to-end Simultaneous Speech-to-speech Translation with Your Voice

This technical report introduces ByteDance Seed's Seed LiveInterpret 2.0, an end-to-end simultaneous interpretation model that unifies speech-to-speech simultaneous translation with cross-lingual voice cloning. Built on the Seed LLM series with an audio encoder, the model was continually trained on ~100 billion tokens of multitask multimodal data, then supervised-finetuned on human-annotated data (learning read/write policies, multi-speaker distinction, translation, and cloning), and finally trained with a two-stage RL framework: first a single-round reward across five dimensions (detection accuracy, translation proactiveness, translation quality, duration compliance, format consistency), then multi-round rewards with lag penalties and sequence-level quality, stabilized with adaptive KL penalties and PPO. On the RealSI long-audio benchmark, Chinese-to-English speech-to-text VIP reached 79.5 and English-to-Chinese 70.1, well above four commercial systems and SeamlessStreaming; speech-to-speech SVIP scores were 67.8 and 64.7, with the system being the only one in the comparison supporting voice cloning. Cloned-voice average latency dropped from nearly 10 seconds to about 3 seconds. Ablations show that using only the duration reward makes the model shorten audio by ~35% at the cost of BLEURT, while adding quality rewards mitigates this; the two-stage training beats single-reward schemes on both quality and latency.

## Practical use

Useful for understanding speech-to-speech simultaneous interpretation system architecture (multimodal LLM + streaming audio input + autoregressive speech synthesis), verifiable reward design and PPO stabilization techniques for the task (adaptive KL, two-stage rewards), and the use of metrics like VIP/SVIP, AL, and FLAL. The reward-attack ablation is directly relevant to RL training of similar systems.

## Evidence and limitations

Evaluation is limited to bidirectional Chinese-English, mainly on RealSI and some internal datasets; anonymized commercial baselines and some systems' rewriting strategies limit comparability, and human interpreters are not fully comparable. Translation quality relies mainly on human evaluation with BLEURT/COMET as reference only; most commercial systems lack speech-to-speech support so no direct equivalent comparison exists. Voice cloning involves speaker identity, and the report does not discuss voice authorization or privacy; the model reflects the report date (September 2025) with no guarantee of subsequent product status.

[Source](https://arxiv.org/pdf/2507.17527)
