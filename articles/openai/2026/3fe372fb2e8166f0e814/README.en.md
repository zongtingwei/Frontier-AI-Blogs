# Cloudflare links vulnerability discovery to defense with OpenAI

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-21

Cloudflare's early-access Vulnerability Discovery and Remediation service, delivered via Cloudflare Managed Defense, uses OpenAI models invoked through Daybreak to investigate customer-authorized code and identify potential vulnerabilities. Findings are prioritized using live traffic data and security signals, with suggested patches and custom WAF rules prepared for customer review, and customers retain final control over changes. The company also says all of its software developers use Codex to boost output, citing a four-person team that rebuilt a product and tested it to launch in three days at roughly $1,100 in token costs, officially estimated to have otherwise required about 10x the development resources.

## Practical use

Shows how an enterprise combines source-code vulnerability investigation with production evidence (whether affected routes are active, whether suspicious traffic was received, existing protections) to prioritize security work, plus a concrete case of using Codex to compress a product rebuild timeline and cost.

## Evidence and limitations

The data is company-reported and the product is in early access; the 10x resource savings and token cost figures are Anderson's estimates and have not been independently verified.

[Source](https://openai.com/index/cloudflare-cyber)
