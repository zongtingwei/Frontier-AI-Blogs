---
article_id: ed1489c8631c87b39cf4
source_content_hash: 357ab238bd1c8942271b028d51ef4432354a676e47ab64c8733bcbdedc6dad29
source_summary_hash: 291ac535825737be26ec689323ae4792526ef4ea710ebcd2057489468ff91d68
generated_at: '2026-12-09T00:50:02+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: involved a chain of logic flaws in software shared by Microsoft Exchange
  Server
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-09T00:50:54+00:00'
  input_hash: 3260cddc3e244a36e6e17ae0458b8d202c8a56a7c46c1044e2436d35e23214a0
---

# Scaling a coordinated response to critical vulnerabilities

The blog describes OpenAI working with security vendors to coordinate responses to critical vulnerabilities in widely used software using Codex and the Daybreak models. Searchlight Cyber researcher Adam Kues used Codex to discover a vulnerability in Windows .NET called NemesIIS, involving a chain of logic flaws in software shared by Microsoft Exchange Server and SharePoint Server. OpenAI used Codex to analyze binaries of both products, verifying that Exchange was vulnerable to unauthenticated remote code execution (RCE) while exploitation on SharePoint required an account with site content editing permissions; they then reported it to Microsoft with Searchlight Cyber, notified CISA, and used Codex in a lab to design and test interim mitigations. The blog also cites a prior coordinated disclosure case where Calif's models found a critical PHP vulnerability, and efforts to expand trusted researcher access to Daybreak.

## Practical use

Shows concrete uses of AI in vulnerability verification: analyzing binaries, comparing how different products use the same shared code, confirming affected versions and configurations, and testing interim mitigations before a patch ships—a useful reference for security teams on AI-assisted vulnerability response.

## Evidence and limitations

Findings are based on systems tested by OpenAI and Searchlight Cyber in their own controlled environments, and exploitation conditions vary by product configuration; some external links in the blog are unverified, and the effectiveness of the mitigations depends on subsequent official disclosures.

[Source](https://openai.com/index/vulnerability-response-with-ai)
