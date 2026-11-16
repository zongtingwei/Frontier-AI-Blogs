# ShieldGemma 2 Model Card

[Google reports](../../../../indexes/en/google/reports.md) · [Archived HTML](files/632eae318c49b02f63a9cb466f067816440691e843540813a9f421bde57bdf35.html?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Updated 17 June 2025

ShieldGemma 2 is a 4-billion-parameter image safety classifier instruction-tuned on the Gemma 3 4B IT checkpoint, judging whether synthetic or natural images violate a given safety policy. It takes an image plus policy-defining prompt instructions and outputs probabilities for 'Yes'/'No' tokens, with high 'Yes' scores indicating violations; both scores can be used for classification metrics and calibration. Suggested uses are as an input filter for vision-language models or an output filter for image generation systems, covering sexually explicit, dangerous, and violent content in English only; training data comes from a WebLI natural-image subset and internally generated synthetic images, filtered for CSAM, using TPUv5e, JAX, and ML Pathways. Internal benchmarks of roughly 500 examples per category (positive rates 39%/67%/32% for sexual/dangerous/violent) report ShieldGemma 2 at 87.6/89.7/88.6 (sexual), 95.6/91.9/93.7 (dangerous), and 80.3/90.4/85.0 (violent), compared against LlavaGuard 7B, GPT-4o mini, and Gemma-3-4B-IT, though the report does not name the metric these figures correspond to.

## Practical use

Serves as a reference for building image safety filters: it documents the input/output format (Yes/No token probabilities), the official prompt templates, default policy text for the three harm categories, and internal benchmark comparisons with similar-size open alternatives for model selection or reproducing evaluation setups.

## Evidence and limitations

Internal benchmarks were synthesized by Google's own data pipelines, and the report notes that content moderation benchmarks are limited, so training and evaluation data may not represent real-world scenarios; the model is highly sensitive to user-defined safety policy wording and may behave unpredictably on linguistic ambiguity and nuance. Table figures lack named metrics; external dataset evaluations appear only in later technical reports and are not included on this page, and the model is subject to Google's prohibited-use policy.

[Source](https://ai.google.dev/gemma/docs/shieldgemma/model_card_2)
