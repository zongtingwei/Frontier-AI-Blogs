---
article_id: a60927c0fbd62649557b
source_content_hash: 8444c501d15fd33d7979ac110eb95fe6bb1a64298be4699d99f80ebe51427621
source_summary_hash: 652df3fc13947e800d7c3d38f02011ccef3507da564d54641310e2638f7cfa94
generated_at: '2026-12-19T06:29:43+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: The proxy runs in your network, but some session data still reaches
  Anthropic
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-19T06:29:43+00:00'
  input_hash: b23a3beb67322581b8485196c0a4c8d653add57760b639c0a6647806bbfaabae
---

# Self-Hosted Agent Proxy for Claude Code Available in Beta

The changelog introduces the self-hosted Agent Proxy as a Linux program deployed within an organization's network between self-hosted Claude Code sessions and the services they call. It checks each request with Anthropic's servers and adds user credentials to allowed requests. The beta was available to eligible Team and Enterprise organizations running Claude Code on self-hosted runners and required Claude Tag to be configured.

## Practical use

It describes a deployment path for centralized request checks and credential injection in self-hosted Claude Code environments, while highlighting the data-flow and network-isolation issues administrators should assess first.

## Evidence and limitations

Although the proxy runs locally, some session data still reaches Anthropic, and request details may contain cookies or API keys. Without network rules restricting runners to the proxy, sessions can connect directly to other hosts.

[Source](https://claude.com/changelog/proxy-for-self-hosted-claude-code)
