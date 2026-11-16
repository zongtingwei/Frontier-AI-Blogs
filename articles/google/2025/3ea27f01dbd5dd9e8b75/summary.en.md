---
article_id: 3ea27f01dbd5dd9e8b75
source_content_hash: 59217eac408a816cb8c832f1c547be94c0b6a9afd2c28225873c61062f729ecb
source_summary_hash: 3b5a876a08f9ea7d51496a71f7ab8bca26652ef69c5dac2a9dd21db91a0ef3af
generated_at: '2026-11-16T15:49:48+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the final suite score is an average of the four components
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:50+00:00'
  input_hash: cb40f10986498d89dce8451f7edeac9e74196753c8d9188d589bfe41742093a2
---

# The FACTS Leaderboard: A Comprehensive Benchmark for Large Language Model Factuality

Google's technical report introduces FACTS Leaderboard, a continuously maintained online factuality evaluation suite hosted on Kaggle, with four sub-leaderboards: FACTS Multimodal (~1500 image QA items), FACTS Parametric (2104 closed-book QA pairs), FACTS Search (1884 questions using a unified Brave Search API), and FACTS Grounding v2 (checks whether long-form answers are grounded in provided documents, updated to dual judges of Gemini 2.5 Flash and GPT-5 with new v2 prompts). Sub-leaderboards are scored by automated judge models, with the overall FACTS Score being the average of the four sub-scores, and data split into public and private parts to guard against overfitting. Gemini 3 Pro leads at 68.8, followed by Gemini 2.5 Pro (62.1) and GPT-5 (61.8), with Grok 4 Fast lowest at 36.0; the top score of only ~69% shows substantial room for improvement. Judge–human agreement was validated per sub-board, e.g., the Multimodal judge's Coverage correlates with human judgment at Spearman 0.64.

## Practical use

Useful for learning how to systematically evaluate LLM factuality: the four sub-boards cover visual, parametric, search-tool, and document-grounding information sources; benchmark construction methods (adversarial sampling for Parametric, four question types for Search, penalties for ungrounded answers in Grounding) are reference designs for similar evaluations; scores allow cross-model comparison of factuality strengths and weaknesses among API models.

## Evidence and limitations

Results reflect proprietary API models and specific configurations (e.g., Brave Search, designated judge models) as of the report's date (labeled 2025-12-11), and will change with model updates; automated judges show gaps versus human judgment (e.g., Macro F1 around 72–78), so scoring contains noise. The benchmark does not cover video understanding, fast-changing information, or tool-calling factuality scenarios, and the leaderboard updates dynamically, so rankings in the report are a snapshot in time.

[Source](https://storage.googleapis.com/deepmind-media/FACTS/FACTS_benchmark_suite_paper.pdf)
