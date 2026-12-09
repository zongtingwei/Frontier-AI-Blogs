---
article_id: 407ecc61b0307a0a6098
source_content_hash: 42aca60b8514b4743a5aec29674fa9b5c3a1f1abaeb488a3278beaf00f91b43e
source_summary_hash: 6aa1e3a5b346623f72bc7aca92d39e91207fddfa7d9da24e1a78ac9607e377c4
generated_at: '2026-12-09T00:50:05+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: lets agents access tools and systems with a traceable identity and
  scoped access
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-09T00:50:55+00:00'
  input_hash: 01a71167d46882be5bb95dbec860adf077feb9adcde57d07df520ae1db6c4c36
---

# Workload Authorization Grant: an open standard for secure agent access

The post introduces Workload Authorization Grant (WAG), an open standard Anthropic helped develop that builds on OAuth to issue each agent short-lived, traceable credentials with scoped permissions, replacing shared API keys or service accounts. WAG has been submitted as an IETF draft co-authored by engineers from Anthropic, Defakto, Okta, OpenAI, and Ping Identity. The post reports support in Claude Tag (public beta) and Claude Managed Agents (private beta), MCP servers from Datadog and PostHog, and Defakto, with Okta in development and CVS Health using it to connect internal MCP servers.

## Practical use

Enterprise security teams can use the standard to design revocable, per-agent access controls for agents, and developers of MCP servers and agent platforms can implement WAG support based on the IETF draft and protocol extension documentation.

## Evidence and limitations

The content is an official announcement with support status reported at the time: Claude Tag is in public beta and Claude Managed Agents in private beta. Enterprise cases such as CVS Health are vendor-reported, and the standard is still at the IETF draft stage.

[Source](https://claude.com/resources/articles/workload-authorization-grant)
