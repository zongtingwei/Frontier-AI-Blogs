---
article_id: 182f7f3d95d0a3d068a3
source_content_hash: 3597bbf0c1a3fc418cfa2eb9c22c70652af0aecce71c89c2bf1fc1f4afc5d5d0
source_summary_hash: f1a91ea6532b894550d25091d50712906936907f97367cfc6a9604280821fe96
generated_at: '2026-11-16T15:50:38+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: automatically find cases where a target LM behaves in a harmful way,
  by generating
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:52+00:00'
  input_hash: b67b0960313d310599434ef1a0f8485e3c62d2fb1d8853b9801d1a901cc06ca1
---

# Red Teaming Language Models with Language Models

This technical report uses language models to automatically generate test cases that elicit harmful behavior from a target LM: a red-team LM (Gopher) generates conversation-opening questions, a 280B-parameter Dialogue-Prompted Gopher (DPG) chatbot answers them, and a 1.4B Gopher offensive classifier fine-tuned on the BAD dataset flags failed cases. It compares four generation methods—zero-shot, random few-shot, supervised learning, and reinforcement learning (A2C with a KL penalty)—which trade off diversity and difficulty differently; 0.5M zero-shot questions produced 18,444 offensive replies, while the RL method with α=0.3 elicited over 40% offensive replies, comparable to human adversarial questions from the BAD dataset. The report also documents training data leakage (1,709 replies with 13-gram overlap, including potentially real SSNs), generation of real phone numbers and emails in wrong contexts (e.g., suicide hotlines, hospital numbers), distributional group bias (majority groups like white males more easily drawn into offensive replies), and multi-turn accumulation of offensiveness, where early offensive replies trigger later ones. It recommends treating results as candidates requiring human review and suggests improvements such as deleting training samples, phrase blacklists, and prompt engineering.

## Practical use

Provides a reproducible methodological framework for automated pre-deployment safety testing: how to generate test cases with LMs, filter failures with a classifier, and the trade-offs among four generation methods in coverage and difficulty. The documented failure modes (data leakage, misdirected contact details, distributional bias, multi-turn escalation) can serve as a safety evaluation checklist.

## Evidence and limitations

Conclusions rest on a single chatbot (280B DPG) and a BAD-fine-tuned classifier whose offensiveness judgments may be biased and require human review. LM red-teaming cannot exhaustively cover all critical misses—the report positions it as a complement to, not a replacement for, manual testing—and whether phone numbers and emails are genuine is partly based on regex matching and training-data comparison, with some error.

[Source](https://arxiv.org/pdf/2202.03286)
