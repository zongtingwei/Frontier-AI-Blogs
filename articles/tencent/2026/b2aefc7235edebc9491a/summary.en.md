---
article_id: b2aefc7235edebc9491a
source_content_hash: cadae60d7673d6afa3fe238f75811b3e6b062d489985e25e407d6ca296a6d8d2
source_summary_hash: 4f6696e09dd4021cda1d01de6b2ed664fb4a31b53f11cf2d954ed942288b5a2b
generated_at: '2026-11-21T03:17:15+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 224B total parameters (including 64B Engram parameters) with just 12B
  active parameters per token
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-21T03:18:08+00:00'
  input_hash: 0a73972535dfc9bba8a8a777d3eb9475d1a932048dd8de590f065f0bc8114873
---

# Introducing Hy4 flash: Ultimate cost-efficiency for everyday productivity

Tencent released Hy4 flash, a cost-focused multimodal model with 224B total parameters (including 64B Engram), 12B active per token, native multimodality, and 1M context, priced well below Hy4 ($0.070 per million input tokens). It uses hybrid attention, LatentMoE, and Engram, with a KV cache 1/24 of Hy3's; training used Hy4 self-distillation plus reinforcement learning, and inference combines megakernels, 4-bit quantization, and DFly for over 150 tokens/s decoding. Tencent reports that on its internal benchmark WorkIndex, per-task cost is 1/20 of Hy4 and 1/13 of Hy4 preview, with slightly higher task performance than Hy4 preview.

## Practical use

Useful for evaluating low-cost, high-throughput model choices: it explains how hybrid attention, LatentMoE, and Engram reduce KV cache and how 4-bit quantization and megakernels affect decoding speed, and includes real-world results from Tencent's internal WorkBuddy, WeCom, WeChat Pay, and Honor of Kings deployments.

## Evidence and limitations

Cost and performance figures come mainly from Tencent's own WorkIndex benchmark, internal blind tests (85 internal users, 259 tasks), and self-reported evaluations by business teams, with no third-party independent verification; the business-scenario conclusions reflect only those internal evaluations at the time. The free and 50%-off API promotions are time-limited (until November 30).

[Source](https://hunyuan.tencent.com/hy4-flash)
