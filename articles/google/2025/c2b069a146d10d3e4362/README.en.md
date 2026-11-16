# DeepSearchQA: Bridging the Comprehensiveness Gap for Deep Research Agents

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/46d7f2668c09444ac8a0cf756a8a2b95d7396c699d9f35d735fcb2dc12b27e5e.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-12-11

A technical report from Google DeepMind and collaborators introduces DeepSearchQA, a benchmark of 900 human-designed prompts across 17 fields that requires agents to perform multi-step search and produce exhaustive answer lists rather than single answers. Tasks are organized as causal chains, testing systematic information gathering, entity deduplication, and stopping criteria in open search spaces; answer sets were validated through three-stage human review, and all questions are time-anchored to reduce web data drift. Evaluation uses result-based F1 (harmonic mean of precision and recall) plus four binary classification metrics, with Gemini 2.5 Flash as a zero-shot LLM judge, run independently on Kaggle. Results show Gemini Deep Research Agent leading (F1 81.90, 66.09% all-correct) and GPT-5 Pro High Reasoning (F1 78.98, 65.18% all-correct); smaller models degrade sharply, e.g. Gemini 2.5 Flash scored F1 42.99 with a 45.27% all-wrong rate. Main failure modes include premature stopping (under-search), hedging by emitting many low-confidence answers to boost recall, and constraint-filtering failures.

## Practical use

Useful for diagnosing specific weaknesses of deep research agents in exhaustive retrieval: the roughly 13–15 percentage point gap between F1 and strict all-correct rates quantifies the 'last mile' problem. The three-stage answer validation process, task complexity taxonomy (structured retrieval, context management, logical reasoning), and failure mode classification can be directly reused for agent evaluation design or retrieval strategy improvements; the benchmark accepts open submissions via a Kaggle leaderboard.

## Evidence and limitations

Evaluation only inspects final answer sets and treats agents as black boxes, so it cannot distinguish correct reasoning from lucky guesses. It assumes static web pages, so ground truth may go stale if source sites change or delete content and requires periodic manual review; the judge is a single LLM (Gemini 2.5 Flash) judging semantic equivalence zero-shot, with its judgment error not separately quantified; rankings reflect a single evaluation at the report's publication time and not sustained model performance.

[Source](https://storage.googleapis.com/deepmind-media/DeepSearchQA/DeepSearchQA_benchmark_paper.pdf)
