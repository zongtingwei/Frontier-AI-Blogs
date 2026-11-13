---
article_id: 933a0ff99ac0a33b3cd0
source_content_hash: c1c96deb9c7f7e52be3113efe7c45e29bc233ff824da54ef96cfdbe9cbb9332a
source_summary_hash: 23386e93eabc1ee772a06be213490c1755fd0481b0f00003f60392108b992e0d
generated_at: '2026-11-13T15:27:18+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: 'we propose

  a dynamic policy allowing only URLs previously visited by an independent

  search index'
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:11+00:00'
  input_hash: 6d03af0c4cb7738dc3105336784b4b8fd66500a56d0a43d523fca8e6dcbf9aab
---

# Preventing URL-Based Data Exfiltration in Language-Model Agents: A Technical Report on ChatGPT Agent Mitigations

The report formalizes a threat model in which prompt injection induces an agent to retrieve a URL containing sensitive user data, such as https://www.badwebsite.com/?data=..., while attackers can influence only resource retrieval through GET requests and cannot control request headers or bodies. An initial manually maintained domain allowlist covered approximately 10% of URLs users actually visited and could be bypassed through open redirects, including those on google.com; the replacement dynamically allows exact matches, after URL normalization, against URLs already indexed by an independent OpenAI search crawler without access to user data, treating previously crawled URLs as free of user information and therefore safe, with reported eventual coverage exceeding 80% of user-visited URLs. The report discusses known incidents including January 2024 conversation-data exfiltration, a WebPilot cross-plugin attack, and indirect prompt injection against Writer.com, alongside theoretical bypasses such as a difficult-to-execute “keyboard attack” that pre-crawls many URLs encoding personal data; the mechanism protects against exfiltration during resource loading but does not ensure that retrieved content is safe or free of prompt injection.

## Practical use

The report presents a concrete URL-level enforcement mechanism based on explicit security assumptions in place of heuristic precision–recall trade-offs, covering the threat model, URL normalization, and real attack cases. Its reported coverage improvement from approximately 10% to over 80% offers a reference for designing agent safeguards and assessing prompt-injection exfiltration risks.

## Evidence and limitations

The security guarantee covers only URL-based data exfiltration, not resource-content safety; URLs containing session information cannot be covered by the index, and bypasses such as keyboard attacks remain theoretically possible. The analysis and coverage figures are internally reported by OpenAI without apparent independent validation, and the report describes the mechanism as a compensating control requiring continued monitoring for new attacks, rather than a solved problem.

[Source](https://cdn.openai.com/pdf/dd8e7875-e606-42b4-80a1-f824e4e11cf4/prevent-url-data-exfil.pdf)
