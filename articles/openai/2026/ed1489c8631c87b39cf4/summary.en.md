---
article_id: ed1489c8631c87b39cf4
source_content_hash: 357ab238bd1c8942271b028d51ef4432354a676e47ab64c8733bcbdedc6dad29
source_summary_hash: 8309b118a0614cd292f8af5b205686677c5662294a52d0816446319cfff5a627
generated_at: '2026-12-16T03:46:54+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: an attacker could run code without signing in (unauthenticated remote
  code execution, or RCE)
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:48:17+00:00'
  input_hash: b634a5f1ce68fa9a0cb9ab0ddb556e8207b0b48011122afc106cfd88f38f97b1
---

# Scaling a coordinated response to critical vulnerabilities

OpenAI's blog describes using Codex and the Daybreak model to coordinate vulnerability disclosure: working with researchers, developers, and security vendors to track vulnerabilities across products, confirm the scope of impact, and test interim mitigations before patches ship. One case study features Searchlight Cyber's Adam Kues using Codex to discover the NemesIIS vulnerability chain affecting Microsoft Exchange Server and SharePoint Server on .NET. Testing showed unauthenticated remote code execution (RCE) was achievable on Exchange, while SharePoint required an account with content-editing permissions; the findings were jointly reported to Microsoft and CISA was notified, and Microsoft developed a patch.

## Practical use

Helps security teams understand how AI can accelerate vulnerability analysis, impact scoping, and mitigation design, and clarifies for teams running both Exchange and SharePoint that the affected conditions differ, informing patch prioritization.

## Evidence and limitations

Results are based on tests by OpenAI and partners in their own controlled research environments on specific system versions, and reportedly may not apply to all configurations. The patch was developed by Microsoft, and the interim mitigations were designed and tested in the lab without validation in large-scale production environments.

[Source](https://openai.com/index/vulnerability-response-with-ai)
