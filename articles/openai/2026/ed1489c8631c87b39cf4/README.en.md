# Scaling a coordinated response to critical vulnerabilities

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-08

OpenAI's blog describes using Codex and the Daybreak model to coordinate vulnerability disclosure: working with researchers, developers, and security vendors to track vulnerabilities across products, confirm the scope of impact, and test interim mitigations before patches ship. One case study features Searchlight Cyber's Adam Kues using Codex to discover the NemesIIS vulnerability chain affecting Microsoft Exchange Server and SharePoint Server on .NET. Testing showed unauthenticated remote code execution (RCE) was achievable on Exchange, while SharePoint required an account with content-editing permissions; the findings were jointly reported to Microsoft and CISA was notified, and Microsoft developed a patch.

## Practical use

Helps security teams understand how AI can accelerate vulnerability analysis, impact scoping, and mitigation design, and clarifies for teams running both Exchange and SharePoint that the affected conditions differ, informing patch prioritization.

## Evidence and limitations

Results are based on tests by OpenAI and partners in their own controlled research environments on specific system versions, and reportedly may not apply to all configurations. The patch was developed by Microsoft, and the interim mitigations were designed and tested in the lab without validation in large-scale production environments.

[Source](https://openai.com/index/vulnerability-response-with-ai)
