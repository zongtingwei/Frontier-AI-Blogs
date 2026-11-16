# The FACTS Leaderboard: A Comprehensive Benchmark for Large Language Model Factuality

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/f079762c7a3ce79e725e79fa009fa3afd63eb3cbf77f6507c1f9901640752cb7.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-12-11

Google's technical report introduces FACTS Leaderboard, a continuously maintained online factuality evaluation suite hosted on Kaggle, with four sub-leaderboards: FACTS Multimodal (~1500 image QA items), FACTS Parametric (2104 closed-book QA pairs), FACTS Search (1884 questions using a unified Brave Search API), and FACTS Grounding v2 (checks whether long-form answers are grounded in provided documents, updated to dual judges of Gemini 2.5 Flash and GPT-5 with new v2 prompts). Sub-leaderboards are scored by automated judge models, with the overall FACTS Score being the average of the four sub-scores, and data split into public and private parts to guard against overfitting. Gemini 3 Pro leads at 68.8, followed by Gemini 2.5 Pro (62.1) and GPT-5 (61.8), with Grok 4 Fast lowest at 36.0; the top score of only ~69% shows substantial room for improvement. Judge–human agreement was validated per sub-board, e.g., the Multimodal judge's Coverage correlates with human judgment at Spearman 0.64.

## Practical use

Useful for learning how to systematically evaluate LLM factuality: the four sub-boards cover visual, parametric, search-tool, and document-grounding information sources; benchmark construction methods (adversarial sampling for Parametric, four question types for Search, penalties for ungrounded answers in Grounding) are reference designs for similar evaluations; scores allow cross-model comparison of factuality strengths and weaknesses among API models.

## Evidence and limitations

Results reflect proprietary API models and specific configurations (e.g., Brave Search, designated judge models) as of the report's date (labeled 2025-12-11), and will change with model updates; automated judges show gaps versus human judgment (e.g., Macro F1 around 72–78), so scoring contains noise. The benchmark does not cover video understanding, fast-changing information, or tool-calling factuality scenarios, and the leaderboard updates dynamically, so rankings in the report are a snapshot in time.

[Source](https://storage.googleapis.com/deepmind-media/FACTS/FACTS_benchmark_suite_paper.pdf)
