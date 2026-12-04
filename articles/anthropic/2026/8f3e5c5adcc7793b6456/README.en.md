# Fast mode for Claude Opus 5.5 leaves research preview

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-15

The blog states that fast mode for Claude Opus 5.5 no longer required access requests or the fast-mode-2026-02-01 beta header, although continuing to send the header would not break anything. The Start, Build, and Scale usage tiers each receive a default fast mode rate limit, and Azure-hosted deployments can also use it through Claude in Microsoft Foundry. Claude Opus 5 and Opus 4.8 remain in research preview, so requests to those models must retain the beta header.

## Practical use

Opus 5.5 users can remove preview access and header requirements and adjust deployments while distinguishing models that still require the legacy header.

## Evidence and limitations

No tier-specific rate-limit values or latency improvements are provided. Leaving preview applies only to Opus 5.5, not Opus 5 or Opus 4.8.

[Source](https://claude.com/changelog/fast-mode-opus-5-5-leaves-research-preview)
