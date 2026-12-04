# Claude Cowork Beta Support for EDR Sensors

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-02

The changelog said security teams could run an endpoint detection and response sensor inside the virtual machine where Claude Cowork executed code, exposing activity that the computer's own sensor could not see. The sensor reported detected activity to tools already used by the security team but did not block it. The beta covered local Cowork sessions in Claude Desktop on macOS and Windows.

## Practical use

Enterprise security teams could use the information to assess how to bring activity inside Cowork virtual machines into existing monitoring workflows and understand its deployment and visibility boundaries.

## Evidence and limitations

The beta applied to Team and Enterprise plans and deployments through Amazon Bedrock, Google Cloud, or Microsoft Foundry. Nothing was installed until IT deployed a supported vendor's sensor through MDM. The sensor detected and reported activity but did not prevent it.

[Source](https://claude.com/changelog/cowork-edr-sensors-beta)
