---
article_id: a9fa2ff701351484cb2a
source_content_hash: cb84d239ec9d9dd7fe22978ca220a4762e65d2720d3db309b4d4dd3478ef6d25
source_summary_hash: 2b6acc269d68ab45003a8d316aab4fd2b47377df04e8a0682ad8dc4cba23aaa8
generated_at: '2026-12-04T12:15:45+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: If a key leaks, requests to covered services from addresses outside
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:15:46+00:00'
  input_hash: d3816c0e4be64f13cdfce06f4d6d538b1c3557d4733aa17383b7822a4346f126
---

# Self-Service IP Allowlists in the Claude Console

The post says organizations could configure an IP allowlist in the Claude Console to restrict where their API keys worked. If a key leaked, requests to covered services from addresses outside the list were refused, making the key harder to use. Each organization could add up to 1,000 IPv4 or IPv6 addresses or CIDR ranges. Because an allowlist limited where a key worked but not how long it remained valid, the post recommended pairing it with short key expiration or Workload Identity Federation.

## Practical use

It adds a network-origin barrier against use of leaked API keys and can be combined with expiration or federated identity controls.

## Evidence and limitations

IP allowlists were in beta and restricted origins for covered services, not key lifetime. Claude Enterprise administrators could manage their own lists without going through Anthropic.

[Source](https://claude.com/changelog/ip-allowlist-self-serve)
