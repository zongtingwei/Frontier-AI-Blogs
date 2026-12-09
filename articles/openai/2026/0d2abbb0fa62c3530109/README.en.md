# Keeping your data safe when an AI agent clicks a link

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-01-28

OpenAI's blog describes the URL-based data exfiltration risk facing ChatGPT agents when automatically fetching web pages: via prompt injection, attackers can trick the model into requesting a URL that embeds users' private information, which is then readable in the attacker's server logs. OpenAI's mitigation uses a separate crawler index of public URLs, so agents only automatically load addresses already seen in the index, and unverified links require user confirmation before opening. The post explains that domain allowlists alone are insufficient, because redirects can bypass checks and overly strict rules cause false positives.

## Practical use

Readers can learn how URL exfiltration attacks work (e.g., leaking data in the background by loading images or preview links) and the design approach of validating URLs against an independent public index. Researchers can consult the linked paper for technical details, and the company invites responsible disclosure of related vulnerabilities.

## Evidence and limitations

The safeguard only prevents leaking user data through URLs themselves; it does not ensure web content is trustworthy, free of misleading instructions, or safe from social engineering. The blog is a vendor's own account, represents one layer of defense-in-depth, and the measures will be adjusted as attack techniques evolve.

[Source](https://openai.com/index/ai-agent-link-safety)
