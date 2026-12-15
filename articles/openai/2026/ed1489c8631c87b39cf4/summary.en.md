---
article_id: ed1489c8631c87b39cf4
source_content_hash: 28711476c56512f3f6d747e5c09118e9031f73e2f8dd71039f5688eeab901a19
source_summary_hash: 9446b432f6e77f0259e57097fcaa14329c0148f56cd7313c2b1e5b4f862f7272
generated_at: '2026-12-15T03:54:23+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: an attacker could run code without signing in (unauthenticated remote
  code execution, or RCE)
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-15T03:55:27+00:00'
  input_hash: 6a99c9003308ece0ed892c1b7782c19c3cfd7b31012831067a24b70f17e511f0
---

# Scaling a coordinated response to critical vulnerabilities

Searchlight Cyber's Adam Kues used Codex and the Daybreak model to discover the NemesIIS vulnerability in Windows .NET, involving a chain of logic flaws in software shared by Microsoft Exchange Server and SharePoint Server. OpenAI used Codex to analyze binaries from both products and verify in its own controlled research environment: unauthenticated remote code execution (RCE) was achievable on the tested Exchange server, while the tested SharePoint server required an account with permissions to add or edit site content. The two parties jointly reported the issue to Microsoft and notified CISA, and OpenAI also used Codex to design and test an interim mitigation before the patch release.

## Practical use

Shows how AI can be applied in vulnerability response: tracing impact across products, distinguishing risk levels per product, and testing interim mitigations before a patch is ready — a useful reference for security teams on coordinated disclosure and prioritization.

## Evidence and limitations

Test results are based on specific versions and configurations in OpenAI's lab; real-world exposure may differ. The interim mitigation was designed and tested in the lab with no production effectiveness stated; the fix was developed by Microsoft, and the post gives no patch release date or CVE number.

[Source](https://openai.com/index/vulnerability-response-with-ai)
