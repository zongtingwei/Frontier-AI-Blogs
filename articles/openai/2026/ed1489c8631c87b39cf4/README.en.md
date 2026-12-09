# Scaling a coordinated response to critical vulnerabilities

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-08

The blog describes OpenAI working with security vendors to coordinate responses to critical vulnerabilities in widely used software using Codex and the Daybreak models. Searchlight Cyber researcher Adam Kues used Codex to discover a vulnerability in Windows .NET called NemesIIS, involving a chain of logic flaws in software shared by Microsoft Exchange Server and SharePoint Server. OpenAI used Codex to analyze binaries of both products, verifying that Exchange was vulnerable to unauthenticated remote code execution (RCE) while exploitation on SharePoint required an account with site content editing permissions; they then reported it to Microsoft with Searchlight Cyber, notified CISA, and used Codex in a lab to design and test interim mitigations. The blog also cites a prior coordinated disclosure case where Calif's models found a critical PHP vulnerability, and efforts to expand trusted researcher access to Daybreak.

## Practical use

Shows concrete uses of AI in vulnerability verification: analyzing binaries, comparing how different products use the same shared code, confirming affected versions and configurations, and testing interim mitigations before a patch ships—a useful reference for security teams on AI-assisted vulnerability response.

## Evidence and limitations

Findings are based on systems tested by OpenAI and Searchlight Cyber in their own controlled environments, and exploitation conditions vary by product configuration; some external links in the blog are unverified, and the effectiveness of the mitigations depends on subsequent official disclosures.

[Source](https://openai.com/index/vulnerability-response-with-ai)
