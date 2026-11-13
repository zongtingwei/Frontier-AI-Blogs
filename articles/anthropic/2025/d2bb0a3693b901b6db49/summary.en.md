---
article_id: d2bb0a3693b901b6db49
source_content_hash: 47cde10c4c01f71609599452b4e753ce373f52453be0104e83299a6ba6277ecd
source_summary_hash: 529c25aa260e6b30e462775de5d8174d0d72d46669675e3c246d62ef217f0734
generated_at: '2026-11-13T10:53:55+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Claude Code can access both tools and resources exposed by MCP servers
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:04+00:00'
  input_hash: 1644f866585189481fe0c30ad8a9ba897f3808d9a9da03090a34b1234dda8af1
---

# Remote MCP support in Claude Code

Claude Code gained remote MCP support at the time, allowing it to read tools and resources exposed by third-party services and perform actions in them without maintaining local servers. Using Sentry error debugging and Linear project context as examples, it shows how developers can connect coding and project work in the terminal; remote services are maintained by vendors with native OAuth account connection.

## Practical use

Suited to teams wanting to bring issue trackers, knowledge bases, and development tools into coding workflows; the remote service integration and authentication approaches can reduce maintenance burden.

## Evidence and limitations

The article gives no compatibility list, reliability testing, or security audit results. Vendor-managed operations and OAuth do not mean all remote services have the same security and availability.

[Source](https://claude.com/resources/articles/claude-code-remote-mcp)
