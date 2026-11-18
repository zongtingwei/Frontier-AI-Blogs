---
article_id: b2aefc7235edebc9491a
source_content_hash: a379ca0fb2c09c2d8b4d3b5d2e67f316b45fde546ae33c52da67b659422a2cb5
source_summary_hash: 53a2d5523450875daaf4129b174c70758645308a8046e0fd65be79c682aa51e3
generated_at: '2026-11-18T03:09:39+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: featuring 224B total parameters (including 64B Engram parameters) with
  just 12B active parameters per token
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-18T03:09:39+00:00'
  input_hash: 7808cb3700c2b834c16059c5e3c011d921421aa703cc0773e78300247fffca39
---

# Tencent Hy4 flash Optimizes Cost and Performance for Everyday Productivity

The blog introduces Hy4 flash with 224B total parameters, including 64B Engram parameters, 12B active parameters per token, native multimodality, and a one-million-token context window. API prices per million tokens were $0.003 for cached input, $0.070 for input, and $0.281 for output. Hybrid attention, LatentMoE, Engram, self-distillation, reinforcement learning, megakernels, four-bit quantization, and DFly were used to reduce cost and increase speed; Tencent reported 50% fewer average output tokens and decoding above 150 tokens per second. It reported overall task performance slightly above Hy4 preview and WorkIndex cost per task at 1/13 of Hy4 preview, 1/20 of Hy4, and 1/8 of the specified DeepSeek model. In a blind evaluation by 85 internal users covering 259 tasks in 27 categories, satisfaction approached Claude Haiku 5.5 and end-to-end completion time was the shortest.

## Practical use

Tencent recommended it for deep search, document processing, slide creation, simple frontend demos, and computer use, while retaining Hy4 for complex long-horizon software engineering. WorkIndex, public agent benchmarks, and partner-scenario results provide evidence for examining tradeoffs among quality, latency, token use, and task cost.

## Evidence and limitations

WorkIndex is an internal benchmark, and the efficiency results from WorkBuddy, Yuanbao, WeChat Pay, WeCom, and other partners are company-reported. The limited blind evaluation does not establish a general advantage. The DeepSeek cost comparison used Max-tier peak-hour pricing. Free and half-price promotions ended November 30, while OpenRouter availability was forthcoming and open-weight release was only a future plan at publication.

[Source](https://hunyuan.tencent.com/hy4-flash)
