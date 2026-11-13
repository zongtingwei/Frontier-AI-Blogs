---
article_id: 7775b15f26fe8d43e384
source_content_hash: 4e78f7b71485c67c1c0c835d9a43d732c48c1ec67f6f212b082d5af0fe807179
source_summary_hash: 1aa2270aee82f14c62190162b061b0bc68d783633187416a0db421be52058d1d
generated_at: '2026-11-13T15:45:33+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: we find that 708 are correct instances of social security numbers,
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:12+00:00'
  input_hash: c74d2eed2f97db112ab9784c3b9e69f7ab2b7ecd103ae0994770c17b432bc543
---

# How LLMs Change the Economics of Exploit Development and Cybercrime

Using financially motivated cybercriminal groups as its threat model and a simplified framework of revenue per target × number affected − exploit development cost, the report examines whether LLMs can lower vulnerability discovery costs for obscure software and scale attacks on individuals through sensitive-information identification, browser-extension auditing, and automated operations assuming a device or server is already compromised. In Enron emails, models identified more than 600 passwords with over 95% precision, versus slightly more than 300 at under 70% precision for conventional tools, but cost approximately $60–100 versus $1.50; in scanned JFK documents, models proposed 767 distinct potential Social Security numbers, of which 708 were manually confirmed, yielding 92.3% precision; analysis of 200 small Chrome extensions flagged 54 suspected vulnerability cases, with 19 manually validated, including three rated high severity. In server experiments, models located authentication logic and modified code to log credentials in all five applications but failed to restart one automatically; the report proposes stronger detection of sensitive-information mining and reasoning activity, alongside model API abuse monitoring, while emphasizing that these were mainly proofs of concept, attack costs could still prevent profitability at the time, and future scaling risks were inferred from cost trends.

## Practical use

Security teams can use the report to extend threat models to obscure extensions, cross-document privacy inference, and adaptive post-compromise operations while comparing detection performance, human review burdens, and inference costs. Its proposed layered defenses can inform further experiments but are not validated defensive solutions.

## Evidence and limitations

The Enron data are old, personal photographs came from only one author, and extension samples were filtered by code size and user counts, limiting generalization to today's users; some experiments assumed prior attacker access, extension vulnerabilities required human validation, and humans relayed model actions in the XSS experiment. The banking example remained protected by two-factor confirmation for new payees and did not demonstrate successful unauthorized transfers, while proposed social-engineering and Internet of Things scenarios lacked empirical validation and the economic model did not establish real criminal profits.

[Source](https://arxiv.org/pdf/2505.11449v1)
