# Self-Service IP Allowlists in the Claude Console

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-05

The post says organizations could configure an IP allowlist in the Claude Console to restrict where their API keys worked. If a key leaked, requests to covered services from addresses outside the list were refused, making the key harder to use. Each organization could add up to 1,000 IPv4 or IPv6 addresses or CIDR ranges. Because an allowlist limited where a key worked but not how long it remained valid, the post recommended pairing it with short key expiration or Workload Identity Federation.

## Practical use

It adds a network-origin barrier against use of leaked API keys and can be combined with expiration or federated identity controls.

## Evidence and limitations

IP allowlists were in beta and restricted origins for covered services, not key lifetime. Claude Enterprise administrators could manage their own lists without going through Anthropic.

[Source](https://claude.com/changelog/ip-allowlist-self-serve)
