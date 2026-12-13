---
article_id: 2349adbe13dcaf9dab14
source_content_hash: c838fc423cf2f0119ecb01431ff1ef6e708ef4383c3557093f3d28bd125170e0
source_summary_hash: 3f7aae311e290c6843e35aa427b516d203572af040d059c9e6074202cf1308d3
generated_at: '2026-12-13T12:42:33+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we see a 47.2% improvement in one of our priority mitigations
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:12+00:00'
  input_hash: 2b0edcdba4619483b00daa69a4dba7753075474836ed563c7da7bce3e3624ae1
---

# Testing and mitigating elections-related risks

Anthropic describes its process for testing models' election-related risks ahead of 2024 elections in multiple countries. External experts first ran deep qualitative Policy Vulnerability Testing (PVT), then coverage was expanded with automated large-scale evaluations; mitigations included system prompt updates, fine-tuning, usage policy revisions, platform auditing, and query redirection, with effectiveness retested using the same protocol. Two case studies: adding a knowledge cutoff date to system prompts yielded a 47.2% improvement on one priority mitigation metric, and fine-tuning increased the model's citation of authoritative sources by 10.4% in appropriate scenarios.

## Practical use

Offers a reusable iterate framework for AI safety teams: expert testing, automated evaluation, mitigation, retesting—plus how to expand test question sets with few-shot prompting and sample human validation of automated eval quality (64 of 700+ EU election questions sampled, 89% relevant). The election questions evaluation dataset is released on Hugging Face for similar testing.

## Evidence and limitations

Improvement percentages come from Anthropic's own automated evaluations and self-reported data; the question set includes model-generated questions (about 11% of the sample was irrelevant) and some results are noisy. Testing focused on EU election administration and does not represent all regions or risk scenarios; the blog describes measures as of that time and does not claim risks were fully eliminated.

[Source](https://www.anthropic.com/news/testing-and-mitigating-elections-related-risks)
