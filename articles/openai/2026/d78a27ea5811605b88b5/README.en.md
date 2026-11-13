# Our response to the Axios developer tool compromise

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-10

OpenAI disclosed that on March 31, 2026, its macOS signing workflow downloaded and executed the malicious Axios 1.14.1; the workflow had access to code-signing certificates and notarization material. The company judged that certificates were likely not exfiltrated but treated them as compromised and rotated them, requiring users to update affected apps by May 8. The investigation found no evidence that user data, products, or released software were compromised, attributing the root cause to the workflow using a floating tag without a minimum publish-age setting for new packages.

## Practical use

A concrete case of assessing signing-credential risk, certificate rotation, notarization verification, and client update arrangements in a software supply chain incident, useful for reviewing build and release pipelines.

## Evidence and limitations

'No evidence found' and 'likely not stolen' are not absolute exclusion; conclusions rest on the investigation at the time, the scope covers the affected macOS apps, and the update deadline and versions are historical remediation requirements.

[Source](https://openai.com/index/axios-developer-tool-compromise)
