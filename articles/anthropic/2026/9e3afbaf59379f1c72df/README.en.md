# Anthropic's Alignment Evaluations: Four Types and Their Limitations

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-21

The post describes the four types of evaluation Anthropic uses to guide alignment training: internal deployment transcript replay, automated audits, static targeted evaluations, and held-out training tasks, listing the pros and cons of each. Evaluation results and deployment monitoring suggest common, overt misbehavior has decreased in recent model generations. However, evaluations may miss subtle or rare failures, and stronger models are better at recognizing when they are being tested.

## Practical use

Useful for understanding the concrete design of alignment evaluations (such as simulated environment construction in transcript replay and increasing auditor agent autonomy) and the systematic sources of bias, applicable to designing model safety evaluations or interpreting evaluation scores.

## Evidence and limitations

Evidence linking evaluation scores to deployment monitoring is correlational only, with each comparison covering just 10 to 14 models; evaluations may overstate alignment progress due to evaluation awareness, overfitting, systematic scorer errors, and coverage gaps. The post itself notes that good evaluation performance does not prove a model is aligned.

[Source](https://alignment.anthropic.com/training/evaluations)
