---
article_id: 364d5c1179362a13dd66
source_content_hash: 74679e6868ab6b43cfbf4e050d0ed6db596f6f9f6ff0708f67ecdcd1b75ae681
source_summary_hash: 5aa982031f0f38fae29572e1c695390d344bbd200fce8a97bfb379d9a5d401a5
generated_at: '2026-12-16T04:24:49+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: achieves an XCOMET-XXL score of 0.6159, significantly outperforming
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:25:59+00:00'
  input_hash: 40f060db14551166ee237322af3f06ecb2d86d41909a6a53ceef9bcd4b11e327
---

# HY-MT1.5 Technical Report: Tencent Hunyuan 1.8B/7B Machine Translation Models

Tencent Hunyuan's HY-MT1.5-1.8B and HY-MT1.5-7B translation models support 33 languages and were trained via general and translation-oriented pretraining, supervised fine-tuning, on-policy distillation (using the trained 7B as teacher on ~1M monolingual samples with token-level reverse KL), and GRPO-based RL with multi-dimensional rubric rewards (accuracy, fluency, consistency, cultural appropriateness, readability). Evaluated with XCOMET-XXL and CometKiwi, the 7B scores 0.8690 on Flores-200 ZH⇔XX and 0.9093 EN⇔XX, 0.6159 on WMT25 (1.8B: 0.5308), and 0.6174 on Chinese⇔minority-language (Tibetan, Mongolian, Uyghur, Kazakh) test sets, exceeding Gemini 3.0 Pro (0.5921); in human evaluation the 1.8B scored 2.74 on average, above compared commercial systems. Latency averages 0.18s for the 1.8B and 0.45s for the 7B; FP8 quantization is near-parity (ZH⇔XX 0.8379 vs 0.8361), Int4 degrades noticeably, and 2-bit uses biased symmetric-quantization QAT. The models also support prompt-driven terminology intervention, contextual translation, and format preservation.

## Practical use

Offers a complete small-model translation training pipeline (distillation, GRPO, multi-dimensional rewards) and quantization deployment options; comparison tables aid model selection and benchmarking, and three prompt templates can be used directly for terminology-, context-, and format-constrained translation.

## Evidence and limitations

Evaluation relies mainly on XCOMET-XXL and CometKiwi automatic metrics plus limited human evaluation covering only the Chinese-English direction; speed tests used 100 short texts averaging 50 tokens, 2-bit weights were not yet released at the time, and commercial API comparisons may not be fully comparable due to language-pair coverage differences (some baselines counted only supported pairs). All results are self-reported as of the report's release.

[Source](https://arxiv.org/pdf/2512.24092)
