---
article_id: 25251f920d0272bb9a3f
source_content_hash: 1003362e49ffe35baff3e3e60b6844f4d6e43480fdfbd2d6200914fb570dc651
source_summary_hash: ebebab0b0f53e8ca8ce131dbf36f27dbf64d28cf13773ce6181c245a7e87540e
generated_at: '2026-12-04T12:17:34+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: You can now give an API key or an
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:34+00:00'
  input_hash: 5aed1e264e3d6f409039a8b79bcadb42384de9f2e0ecc91d981c5e22eb8d205d
---

# Set Expiration Dates on API Keys

The blog introduced end dates for API keys and Admin API keys to limit damage if a key leaked. When creating an API key in the Claude Console, users could choose 3 hours, 1 day, 7 days, 30 days, a custom duration, or Never. An organizational maximum-expiration policy capped presets and custom durations and removed Never. Anthropic emailed creators as expiration approached, except for keys lasting less than 7 days; existing keys were unchanged, and expires_at could be read through the Admin API.

## Practical use

It supports shorter exposure windows for task-specific keys and lifecycle management through organizational policies, notifications, and API-based expiration checks.

## Evidence and limitations

Expiration did not prevent leakage itself. Existing keys were not changed automatically, keys lasting less than 7 days received no warning email, and organizational policies could restrict available durations.

[Source](https://claude.com/changelog/api-key-expiration)
