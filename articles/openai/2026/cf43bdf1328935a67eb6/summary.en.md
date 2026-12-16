---
article_id: cf43bdf1328935a67eb6
source_content_hash: ac785da2bdb2138cb194ed28140f90d420a7960731059496d5778c20c2f8f955
source_summary_hash: a624ba264428420270a8ea883af7bab4cbb50586e8186190d1176ebb5473e498
generated_at: '2026-12-16T03:46:49+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The accuracy is super high and the cost is super low, which totally
  works
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:48:19+00:00'
  input_hash: 44f06cd1ed81d1dd2fa97db761d6a976ff23022059c1f6b29d0bb5b415690d73
---

# Ollive AI keeps agents in check with the Decisions API and Codex

Ollive AI is building an insurance layer for AI accountability, using OpenAI's Decisions API to audit agent sessions line by line against industry rules, customer contract terms, and agent restrictions—for example, a healthcare customer-service demo where the agent read out a member ID without verifying the caller's identity. Developers can use Codex to locate violations, add identity checks, and validate the fix through three simulated calls. The team says an internal pilot showed the system scored 8% higher accuracy than customers' self-assessments, and Mohit Goyal says his coding work has shifted to Codex.

## Practical use

Shows how to use the Decisions API for rule-by-rule auditing of agent sessions and how to use Codex to pinpoint violations, fix them, and run simulated regression tests; readers can also reference its approach of logging agent behavior via Langfuse and Braintrust.

## Evidence and limitations

Accuracy and cost assessments are Ollive's own claims; the 8% accuracy improvement comes from a single-customer pilot comparison, and the healthcare scenario was a demo environment, with no wet-lab or clinical validation provided.

[Source](https://openai.com/business/customer-stories/ollive-ai-decisions-api)
