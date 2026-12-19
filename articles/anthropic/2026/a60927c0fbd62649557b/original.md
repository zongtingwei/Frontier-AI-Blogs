# The self-hosted Agent Proxy for Claude Code is now available in beta

Source: https://claude.com/changelog/proxy-for-self-hosted-claude-code

You can now run the [self-hosted Agent Proxy](https://code.claude.com/docs/en/self-hosted-agent-proxy), a Linux program, in your network between self-hosted Claude Code sessions and the services they call. It checks each request with Anthropic's servers and adds your credentials to allowed requests.

The proxy runs in your network, but some session data still reaches Anthropic, including request details that can contain cookies or API keys. [See what the proxy sends](https://code.claude.com/docs/en/self-hosted-agent-proxy-data). Without network rules that limit your runners to the proxy, sessions can connect to other hosts directly.

The proxy is in beta for eligible Team and Enterprise organizations that run Claude Code on self-hosted runners, and it needs [Claude Tag](https://claude.com/docs/claude-tag/admins/setup-overview) set up. To start, follow the [setup docs](https://code.claude.com/docs/en/self-hosted-agent-proxy-setup).
