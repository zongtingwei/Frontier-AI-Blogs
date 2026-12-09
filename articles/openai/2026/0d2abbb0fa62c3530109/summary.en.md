---
article_id: 0d2abbb0fa62c3530109
source_content_hash: 1a57a69f11aec6e0872a2d45b66567f20a4a7d8e72a8fa283c31f02f2d05caf0
source_summary_hash: b98bb7df5f3e9c88da1b25c4c2a1d755b5360ae69df0bffa4ed610f370414dfe
generated_at: '2026-12-09T00:50:11+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: URL-based data exfiltration, and how we’ve built safeguards to reduce
  the risk
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-09T00:50:54+00:00'
  input_hash: 8491f35831e65594433cba8ca594e1122a79f67261e66d6ddeb357bbe64488d9
---

# Keeping your data safe when an AI agent clicks a link

OpenAI's blog describes the URL-based data exfiltration risk facing ChatGPT agents when automatically fetching web pages: via prompt injection, attackers can trick the model into requesting a URL that embeds users' private information, which is then readable in the attacker's server logs. OpenAI's mitigation uses a separate crawler index of public URLs, so agents only automatically load addresses already seen in the index, and unverified links require user confirmation before opening. The post explains that domain allowlists alone are insufficient, because redirects can bypass checks and overly strict rules cause false positives.

## Practical use

Readers can learn how URL exfiltration attacks work (e.g., leaking data in the background by loading images or preview links) and the design approach of validating URLs against an independent public index. Researchers can consult the linked paper for technical details, and the company invites responsible disclosure of related vulnerabilities.

## Evidence and limitations

The safeguard only prevents leaking user data through URLs themselves; it does not ensure web content is trustworthy, free of misleading instructions, or safe from social engineering. The blog is a vendor's own account, represents one layer of defense-in-depth, and the measures will be adjusted as attack techniques evolve.

[Source](https://openai.com/index/ai-agent-link-safety)
