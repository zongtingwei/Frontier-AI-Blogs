# SAE Research Report: Entity Recognition Directions, Knowledge Awareness, and Hallucination Mechanisms in Language Models

> Related research citation only. Corporate ownership is unverified; excluded from company report listings.


[Archived PDF](files/e59843c25d2c1914053392e947240ab27c9e8c4c729ea2a2ee278c0a33d37f2b.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-02-08

This ICLR 2025 report uses sparse autoencoders—Gemma Scope JumpReLU SAEs for Gemma 2 2B/9B and LlamaScope for Llama 3.1 8B—to identify entity recognition latents in residual streams: at an entity’s final token, some activate almost exclusively for known entities whose attributes the model can recall or for unknown entities, generalizing across Wikidata players, movies, cities, and songs, with the strongest latents concentrated in middle layers. These directions have causal effects: although the SAEs were trained on base models, increasing an unknown-entity latent drives chat-model refusal rates close to 100% across all four entity types, increasing a known-entity latent can induce fabricated answers about unknown entities, and orthogonalizing weights against the direction substantially reduces refusals, indicating that chat fine-tuning reuses an existing base-model mechanism; mechanistic analysis shows that these directions influence factual recall by modulating downstream attribute-extraction heads’ attention to entity tokens, including Gemma 2 2B heads L18H5 and L20H3, and also affect logits for expressing uncertainty when asked whether the model is sure it knows an entity. The report additionally identifies uncertainty-related latents whose activations distinguish correct from incorrect answers, achieving an AUROC of 73.2 and an F1 of approximately 72 after threshold calibration using a layer-13 SAE in Gemma 2B IT; next-token probability analysis on FineWeb rules out the alternative explanation that the latents merely encode token likelihood, while tests on 283 songs released after the August 2024 knowledge cutoff confirm the activation pattern, with known-entity and unknown-entity latent activation rates of 6% and 53%, respectively, in Gemma 2 2B.

## Practical use

The report provides a reusable approach to studying hallucination mechanisms: select SAE latents using known/unknown entity separation scores and t-statistics, then test causality through steering, weight orthogonalization, and activation patching. It can help investigate internal circuits underlying knowledge-related refusals and explore error detection based on internal representations; the code is open source at github.com/javiferran/sae_entities.

## Evidence and limitations

Known/unknown labels depend on fuzzy string matching of attribute answers and may contain errors; the authors acknowledge that interpreting known-entity activation patterns as self-knowledge is an indirect inference, and knowledge awareness does not necessarily imply other forms of self-awareness. The uncertainty latent’s AUROC of 73.2 is an exploratory result rather than a deployment-ready detector, steering coefficient α requires model- and layer-specific tuning, and the conclusions are limited to factual-recall queries in the tested Gemma 2 models and Llama 3.1 8B, with insufficient validation across other models or tasks, so the method should be treated as a research reference.

[Source](https://arxiv.org/pdf/2411.14257)
