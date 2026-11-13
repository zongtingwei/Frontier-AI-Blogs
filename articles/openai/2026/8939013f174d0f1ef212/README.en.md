# Our response to the TanStack npm supply chain attack

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-13

OpenAI reported that the TanStack npm supply chain attack affected two employee devices, with the attacker exfiltrating a small amount of credential material from limited internal code repositories, involving app signing credentials. The company says it isolated systems, rotated credentials, and reviewed signing records, and found no evidence of tampering with user data, production systems, or released software. As a precaution, it replaced its code signing certificate and required a macOS app update; a top-of-page revision extended the update deadline from June 12 to June 26.

## Practical use

Useful for reviewing how development dependency attacks can cascade into signing credentials, and how containment, credential rotation, notarization restrictions, and client migration relate in an incident response.

## Evidence and limitations

Conclusions come from the company's own investigation disclosure; 'no evidence found' does not absolutely rule out impact. The body retains the old date, so it should be read together with the top revision and not treated as current update guidance.

[Source](https://openai.com/index/our-response-to-the-tanstack-npm-supply-chain-attack)
