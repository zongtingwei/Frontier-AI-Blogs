# IMO-Bench Technical Report: A Benchmark Suite for IMO-Level Mathematical Reasoning

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/2fec8ddd80a48ed8bc840cf6114ecf8f45500d92d56ebee0a3150a8be023eb67.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-11-04

The report introduces IMO-Bench, an Olympiad-level benchmark suite reviewed by IMO medalists and mathematicians, comprising IMO-AnswerBench (400 expert-robustified short-answer questions, 100 each in algebra, combinatorics, geometry, and number theory, designed to prevent memorization), IMO-Proof Bench (60 proof problems, 30 basic and 30 advanced, with the advanced set containing 18 new problems, 6 robustified IMO 2024 problems, and 6 USAMO 2025 problems), and IMO-GradingBench (1000 proof-grading samples with human expert scores on a 0–7 scale). Grading uses a Gemini 2.5 Pro-based AnswerAutoGrader and ProofAutoGrader. Results show Gemini Deep Think (IMO Gold) reaching 80.0% on IMO-AnswerBench, about 6.9% ahead of the best non-Gemini model Grok 4, and 65.7% on advanced IMO-Proof Bench, while all non-Gemini models scored below 25% (best: Grok 4 (heavy) at 23.3%). AnswerAutoGrader agreed with human grading ~98.9% on correctness classification, and ProofAutoGrader's Pearson correlation with human scores was 0.93–0.96; common model errors include unsupported assumptions and answer guessing, while the auto-graders miss subtle logical errors or are overly strict on unconventional correct solutions.

## Practical use

Useful for understanding how IMO-level math benchmarks are designed, including problem robustification against memorization, proof grading rubrics (0–7 scale mapped to Correct/Almost/Partial/Incorrect), and auto-grader prompt design. The report publishes the benchmark composition, detailed score tables for mainstream models, and reliability validation methods, suitable for readers building or reproducing math reasoning evaluations or studying the limits of automated proof grading.

## Evidence and limitations

The report is from Google DeepMind and the benchmark was used to develop its own IMO 2025 gold-medal model, so there is a conflict of interest; model scores depend on specific query dates (July–September 2025) and do not reflect current model capability. ProofAutoGrader is not a perfect substitute for human experts—it overestimates scores, misses plausible-looking logical errors, and is overly strict on unexpected correct solutions, with main results anchored to human expert grading; the report itself notes high manual evaluation costs and risk of benchmark contamination once public, and reported gaps (e.g., 6.9%, 42.4%) are self-reported and not independently verified.

[Source](https://arxiv.org/pdf/2511.01846)
