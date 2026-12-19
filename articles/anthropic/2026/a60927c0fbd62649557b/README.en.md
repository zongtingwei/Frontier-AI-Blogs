# Self-Hosted Agent Proxy for Claude Code Available in Beta

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-18

The changelog introduces the self-hosted Agent Proxy as a Linux program deployed within an organization's network between self-hosted Claude Code sessions and the services they call. It checks each request with Anthropic's servers and adds user credentials to allowed requests. The beta was available to eligible Team and Enterprise organizations running Claude Code on self-hosted runners and required Claude Tag to be configured.

## Practical use

It describes a deployment path for centralized request checks and credential injection in self-hosted Claude Code environments, while highlighting the data-flow and network-isolation issues administrators should assess first.

## Evidence and limitations

Although the proxy runs locally, some session data still reaches Anthropic, and request details may contain cookies or API keys. Without network rules restricting runners to the proxy, sessions can connect directly to other hosts.

[Source](https://claude.com/changelog/proxy-for-self-hosted-claude-code)
