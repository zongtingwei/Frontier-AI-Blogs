---
article_id: 7b407445d69b4fc897ac
source_content_hash: a04469722953884c8a8971fcfea271fae2b25b756b3b07dfe95205bbffdfbe65
source_summary_hash: afeb54e666b67cd81ced07a08685b078da56779d79f29adf60b199eafd8af02e
generated_at: '2026-11-16T07:19:23+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: while keeping the pretrained VLM architecture entirely untouched
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:20:27+00:00'
  input_hash: 3aadb0ed53aeb8547720fa5aca18c14dbdafa3f1aa6aa87b29bbf9555b285139
---

# Qwen-Drive-1.0: An Initial Step towards a Vision-Language Foundation Model for Autonomous Driving

Qwen-Drive-1.0 is built on the natively multimodal Qwen3.5-4B, keeping the pretrained VLM architecture untouched while adding two external modules: a BEV perception head that jointly performs 3D object detection, semantic occupancy prediction, and BEV map segmentation, and a Planning Expert that generates 5-second ego trajectories via flow matching. Training used 2.83 million publicly available samples with unified trajectory formatting, enabling stable 10 Hz prediction. The SFT version averaged 69.43 on driving QA and showed competitive results on open-loop, pseudo-closed-loop, and closed-loop benchmarks such as WOD-E2E and NAVSIM.

## Practical use

Shows how to extend a general-purpose VLM with autonomous driving perception and planning via external modules while preserving its general capabilities; the model and training methods are released on GitHub and Hugging Face for driving-scenario adaptation research.

## Evidence and limitations

The benchmark results are self-reported by the blog, with specific decoding settings and Qwen-Plus used as the LingoQA judge. The authors acknowledge that consistency between textual reasoning and generated trajectories still needs improvement, and the closed-loop AlpaSim score is below Alpamayo-1.5.

[Source](https://qwen.ai/blog?id=qwen-drive-1.0)
