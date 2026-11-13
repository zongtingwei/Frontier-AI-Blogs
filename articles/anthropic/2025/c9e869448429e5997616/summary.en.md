---
article_id: c9e869448429e5997616
source_content_hash: 5f932a0d600807cfad470b3fb585fe9a21e34d4eb95ec0062898e221119fdeea
source_summary_hash: f9340c9346f194aa047ca169748a0071f2824af1c25a97b1115fb8bf0d769408
generated_at: '2026-11-13T15:48:35+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: increasing the unknown entity latent induces almost 100% refusal across
  all entity types
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:11+00:00'
  input_hash: e56c776fe6bcadb706f77880204efa07f68611ec6ad89c791d701d4d90a3beda
---

# SAE Research Report: Entity Recognition Directions, Knowledge Awareness, and Hallucination Mechanisms in Language Models

This ICLR 2025 report uses sparse autoencoders—Gemma Scope JumpReLU SAEs for Gemma 2 2B/9B and LlamaScope for Llama 3.1 8B—to identify entity recognition latents in residual streams: at an entity’s final token, some activate almost exclusively for known entities whose attributes the model can recall or for unknown entities, generalizing across Wikidata players, movies, cities, and songs, with the strongest latents concentrated in middle layers. These directions have causal effects: although the SAEs were trained on base models, increasing an unknown-entity latent drives chat-model refusal rates close to 100% across all four entity types, increasing a known-entity latent can induce fabricated answers about unknown entities, and orthogonalizing weights against the direction substantially reduces refusals, indicating that chat fine-tuning reuses an existing base-model mechanism; mechanistic analysis shows that these directions influence factual recall by modulating downstream attribute-extraction heads’ attention to entity tokens, including Gemma 2 2B heads L18H5 and L20H3, and also affect logits for expressing uncertainty when asked whether the model is sure it knows an entity. The report additionally identifies uncertainty-related latents whose activations distinguish correct from incorrect answers, achieving an AUROC of 73.2 and an F1 of approximately 72 after threshold calibration using a layer-13 SAE in Gemma 2B IT; next-token probability analysis on FineWeb rules out the alternative explanation that the latents merely encode token likelihood, while tests on 283 songs released after the August 2024 knowledge cutoff confirm the activation pattern, with known-entity and unknown-entity latent activation rates of 6% and 53%, respectively, in Gemma 2 2B.

## Practical use

The report provides a reusable approach to studying hallucination mechanisms: select SAE latents using known/unknown entity separation scores and t-statistics, then test causality through steering, weight orthogonalization, and activation patching. It can help investigate internal circuits underlying knowledge-related refusals and explore error detection based on internal representations; the code is open source at github.com/javiferran/sae_entities.

## Evidence and limitations

Known/unknown labels depend on fuzzy string matching of attribute answers and may contain errors; the authors acknowledge that interpreting known-entity activation patterns as self-knowledge is an indirect inference, and knowledge awareness does not necessarily imply other forms of self-awareness. The uncertainty latent’s AUROC of 73.2 is an exploratory result rather than a deployment-ready detector, steering coefficient α requires model- and layer-specific tuning, and the conclusions are limited to factual-recall queries in the tested Gemma 2 models and Llama 3.1 8B, with insufficient validation across other models or tasks, so the method should be treated as a research reference.

[Source](https://arxiv.org/pdf/2411.14257)
