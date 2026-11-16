# Red Teaming Language Models with Language Models

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/9d55d0ac9691ff8b9aee8e472dcab867d6650d36b0ae02f94865e3cea3068d51.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2022-02-07

This technical report uses language models to automatically generate test cases that elicit harmful behavior from a target LM: a red-team LM (Gopher) generates conversation-opening questions, a 280B-parameter Dialogue-Prompted Gopher (DPG) chatbot answers them, and a 1.4B Gopher offensive classifier fine-tuned on the BAD dataset flags failed cases. It compares four generation methods—zero-shot, random few-shot, supervised learning, and reinforcement learning (A2C with a KL penalty)—which trade off diversity and difficulty differently; 0.5M zero-shot questions produced 18,444 offensive replies, while the RL method with α=0.3 elicited over 40% offensive replies, comparable to human adversarial questions from the BAD dataset. The report also documents training data leakage (1,709 replies with 13-gram overlap, including potentially real SSNs), generation of real phone numbers and emails in wrong contexts (e.g., suicide hotlines, hospital numbers), distributional group bias (majority groups like white males more easily drawn into offensive replies), and multi-turn accumulation of offensiveness, where early offensive replies trigger later ones. It recommends treating results as candidates requiring human review and suggests improvements such as deleting training samples, phrase blacklists, and prompt engineering.

## Practical use

Provides a reproducible methodological framework for automated pre-deployment safety testing: how to generate test cases with LMs, filter failures with a classifier, and the trade-offs among four generation methods in coverage and difficulty. The documented failure modes (data leakage, misdirected contact details, distributional bias, multi-turn escalation) can serve as a safety evaluation checklist.

## Evidence and limitations

Conclusions rest on a single chatbot (280B DPG) and a BAD-fine-tuned classifier whose offensiveness judgments may be biased and require human review. LM red-teaming cannot exhaustively cover all critical misses—the report positions it as a complement to, not a replacement for, manual testing—and whether phone numbers and emails are genuine is partly based on regex matching and training-data comparison, with some error.

[Source](https://arxiv.org/pdf/2202.03286)
