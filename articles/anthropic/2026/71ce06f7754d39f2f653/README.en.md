# Evaluating and Improving Natural Language Autoencoders

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/a02f77c576e3cf2df15affc3550e0e90650a138a11bc7f1ff153c0cd03deb6e3.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-11-14

This report proposes audit-based evaluations for natural language autoencoders (NLAs, composed of an activation verbalizer and an activation reconstructor trained jointly to minimize activation reconstruction MSE): testing whether NLAs can surface latent knowledge the model cannot state directly (blog author age, book historical era, native language), judging whether multiple-choice errors stem from misleading prompts, and detecting silent fabrication; auxiliary evaluations include taboo, MATH, claim accuracy, and steering sensitivity. Using Qwen3-8B as the audited model and NLA initialization, the authors train with GRPO on FineWeb activations for 500 iterations (batch 256, group size 8, learning rate 5e-6). Improvements include multi-layer input activations (h8–h35), attention pooling over prior-position activations, 50 final iterations of factuality supervision (an LLM judge rewarding true and penalizing false statements), and multi-scale training supporting different mean-pooling widths; the improved NLA outperforms baselines on most evaluations, and on the latent-knowledge evaluation Qwen3-8B judges more accurately when given NLA verbalizations than the raw text. Most evaluations improve sharply in the first 100 iterations, with some plateauing or declining afterwards (e.g., hint influence, blog author age), attributed to limited information in activations, reconstruction objectives not rewarding relevant information, or insufficient optimization.

## Practical use

Provides a reusable, open-source audit evaluation suite and concrete training recipes for NLA/activation-interpretability research, useful for designing audits, choosing pooling widths, and timing factuality supervision; the analysis of how evaluations change over training can guide training duration and recipe choices.

## Evidence and limitations

Evaluations are based on Qwen3-8B and its activation properties, and the report states they do not transfer directly to other models (latent-knowledge settings fail for stronger models like Claude Opus 4.8); the fabrication evaluation has high seed noise and is not used to compare NLA variants, factuality supervision only applies to claims verifiable from context, and training-dynamics conclusions are observational for this setup.

[Source](https://arxiv.org/pdf/2611.19507)
