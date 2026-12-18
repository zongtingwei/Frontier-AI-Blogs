---
article_id: 3fe372fb2e8166f0e814
source_content_hash: 87705b9b21ce41df5a2057009aaa9f44f959b8831b0f250cd004c1ad237934fe
source_summary_hash: 3a6f0bf7f10a14a08fbfb4dab42af88c50a1899faec200b50119195597b29511
generated_at: '2026-12-18T01:58:27+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: uses OpenAI Daybreak with live traffic and security signals to investigate
  vulnerabilities and propose fixes for customer review.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:23+00:00'
  input_hash: d826e6be90ab3e4a5c9770a9ba47001d11cd0cc916e0787c5605642f0a63d072
---

# Cloudflare links vulnerability discovery to defense with OpenAI

Cloudflare's early-access Vulnerability Discovery and Remediation service, delivered via Cloudflare Managed Defense, uses OpenAI models invoked through Daybreak to investigate customer-authorized code and identify potential vulnerabilities. Findings are prioritized using live traffic data and security signals, with suggested patches and custom WAF rules prepared for customer review, and customers retain final control over changes. The company also says all of its software developers use Codex to boost output, citing a four-person team that rebuilt a product and tested it to launch in three days at roughly $1,100 in token costs, officially estimated to have otherwise required about 10x the development resources.

## Practical use

Shows how an enterprise combines source-code vulnerability investigation with production evidence (whether affected routes are active, whether suspicious traffic was received, existing protections) to prioritize security work, plus a concrete case of using Codex to compress a product rebuild timeline and cost.

## Evidence and limitations

The data is company-reported and the product is in early access; the 10x resource savings and token cost figures are Anderson's estimates and have not been independently verified.

[Source](https://openai.com/index/cloudflare-cyber)
