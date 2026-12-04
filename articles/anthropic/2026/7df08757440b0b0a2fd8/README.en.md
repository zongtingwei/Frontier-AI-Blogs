# Pre-Inference Checking Hooks Leave Beta for Claude Enterprise

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-20

The blog states that Inference hooks had left beta for Claude Enterprise organizations. Each governed prompt was sent to an AI security server run by the organization or its security vendor, which returned an allow or deny verdict before inference began. A denied request never reached the model, and its sender saw the server's reason. The hook ran on Anthropic's servers across supported Claude products without device installation. Shadow mode, rollout percentage, and role exclusions supported gradual enforcement, configured by Owners and Primary Owners.

## Practical use

It helps enterprises centrally integrate their own or a vendor's prompt checks before inference and phase in enforcement through shadow operation, percentages, and roles.

## Evidence and limitations

It applied only to enterprise organizations and supported products and required a self-operated security server; interception accuracy, latency, and bypass risks are not validated.

[Source](https://claude.com/changelog/inference-hooks-out-of-beta)
