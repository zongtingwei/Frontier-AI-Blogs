---
article_id: c2b069a146d10d3e4362
source_content_hash: 6a8b0b340bf273af4a6c2d8eb744c8f22e60b763e1b965fbfc9b81d518cd114e
source_summary_hash: 53c0e00bd16d7eaca6269d2b939a4fb047466fdfd8298d7889930592ad2e1b35
generated_at: '2026-11-16T15:49:51+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a 900-prompt benchmark for evaluating agents on difficult multi-step
  information-seeking tasks across 17 different fields
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:37+00:00'
  input_hash: a70e4f217b17f12a67eecd9304c5b3400c63b3e7191eee1ee439440a2ebd8fee
---

# DeepSearchQA: Bridging the Comprehensiveness Gap for Deep Research Agents

A technical report from Google DeepMind and collaborators introduces DeepSearchQA, a benchmark of 900 human-designed prompts across 17 fields that requires agents to perform multi-step search and produce exhaustive answer lists rather than single answers. Tasks are organized as causal chains, testing systematic information gathering, entity deduplication, and stopping criteria in open search spaces; answer sets were validated through three-stage human review, and all questions are time-anchored to reduce web data drift. Evaluation uses result-based F1 (harmonic mean of precision and recall) plus four binary classification metrics, with Gemini 2.5 Flash as a zero-shot LLM judge, run independently on Kaggle. Results show Gemini Deep Research Agent leading (F1 81.90, 66.09% all-correct) and GPT-5 Pro High Reasoning (F1 78.98, 65.18% all-correct); smaller models degrade sharply, e.g. Gemini 2.5 Flash scored F1 42.99 with a 45.27% all-wrong rate. Main failure modes include premature stopping (under-search), hedging by emitting many low-confidence answers to boost recall, and constraint-filtering failures.

## Practical use

Useful for diagnosing specific weaknesses of deep research agents in exhaustive retrieval: the roughly 13–15 percentage point gap between F1 and strict all-correct rates quantifies the 'last mile' problem. The three-stage answer validation process, task complexity taxonomy (structured retrieval, context management, logical reasoning), and failure mode classification can be directly reused for agent evaluation design or retrieval strategy improvements; the benchmark accepts open submissions via a Kaggle leaderboard.

## Evidence and limitations

Evaluation only inspects final answer sets and treats agents as black boxes, so it cannot distinguish correct reasoning from lucky guesses. It assumes static web pages, so ground truth may go stale if source sites change or delete content and requires periodic manual review; the judge is a single LLM (Gemini 2.5 Flash) judging semantic equivalence zero-shot, with its judgment error not separately quantified; rankings reflect a single evaluation at the report's publication time and not sustained model performance.

[Source](https://storage.googleapis.com/deepmind-media/DeepSearchQA/DeepSearchQA_benchmark_paper.pdf)
