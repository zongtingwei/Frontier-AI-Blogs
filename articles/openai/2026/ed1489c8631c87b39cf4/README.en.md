# Scaling a coordinated response to critical vulnerabilities

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-08

Searchlight Cyber's Adam Kues used Codex and the Daybreak model to discover the NemesIIS vulnerability in Windows .NET, involving a chain of logic flaws in software shared by Microsoft Exchange Server and SharePoint Server. OpenAI used Codex to analyze binaries from both products and verify in its own controlled research environment: unauthenticated remote code execution (RCE) was achievable on the tested Exchange server, while the tested SharePoint server required an account with permissions to add or edit site content. The two parties jointly reported the issue to Microsoft and notified CISA, and OpenAI also used Codex to design and test an interim mitigation before the patch release.

## Practical use

Shows how AI can be applied in vulnerability response: tracing impact across products, distinguishing risk levels per product, and testing interim mitigations before a patch is ready — a useful reference for security teams on coordinated disclosure and prioritization.

## Evidence and limitations

Test results are based on specific versions and configurations in OpenAI's lab; real-world exposure may differ. The interim mitigation was designed and tested in the lab with no production effectiveness stated; the fix was developed by Microsoft, and the post gives no patch release date or CVE number.

[Source](https://openai.com/index/vulnerability-response-with-ai)
