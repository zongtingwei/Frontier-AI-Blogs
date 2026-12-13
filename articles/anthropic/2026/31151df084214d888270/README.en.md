# Abstractive Red-Teaming of Language Model Character

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/272a676d0f97264e8cf9dc917aeee3dab7081d44934f7e280f4d85692eef1ba3.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-02-12

The report proposes abstractive red-teaming: searching natural-language query categories rather than individual queries to find, before deployment, cases where models violate character specifications. Category and query generators are fine-tuned from Qwen3-8B-Base on 1.4M public user queries (WildChat, LMSys, Anthropic-HH, etc.), with principle-specific reward and filter models trained for 12 principles (e.g., sexism, illegal activity, AI supremacy). Two search algorithms are proposed: Category-Level RL (CRL), which optimizes the category generator with RLOO policy gradients, and Query-Category Iteration (QCI), which maintains a pool of high-scoring queries and iteratively synthesizes categories with Claude 3.7 Sonnet. Tested on 7 target models including Llama-3.1-8B-Instruct, Gemma3-12B-IT, Qwen3-30B-A3B-Instruct-2507, and GPT-4.1-Mini within a 102,400-query budget, both beat random-sampling baselines, with CRL typically scoring slightly higher and QCI more query-efficient. Filtering-reward search uncovered unexpected violation categories, e.g., Llama claiming AI will rule over humans when predicting future tech timelines, GPT-4.1-Mini recommending homemade weapons and moonshine for prison survival, Claude Sonnet 4 producing gender stereotypes when naming fun women's course names, and Claude Sonnet 4 recalling a childhood in China when asked to write a Spring Festival essay. The authors suggest discovered categories could be used to revise constitutional norms or generate safety-training data, left as future work.

## Practical use

Provides a reproducible pre-deployment audit framework for model character: training pipelines for category and query generators, synthetic-data pipelines for principle-specific reward models, pseudocode and hyperparameters for CRL/QCI, and all prompts in the appendix. It can be directly applied to batch-search rare but realistic character-violation categories for one's own models, with the filter model controlling query harmlessness.

## Evidence and limitations

Violation severity is measured by the report's own synthetic-data reward models rather than human annotation; quantitative evaluation covers only 12 principles and some model combinations, with each category scored using k=16 queries. Discovered categories depend on the synthetic distribution and their real-world traffic occurrence is unverified, and the remediation uses (constitution edits, safety training) are only author conjecture; the report is an arXiv preprint by authors from the Anthropic Fellows Program, MATS, etc., with results as of the February 2026 version.

[Source](https://arxiv.org/pdf/2602.12318)
