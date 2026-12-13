---
article_id: 0b123b145b9d844d77c7
source_content_hash: aa6f65b2c55e16de8ba1bc7c915a9fea94b7dabac0712f8c0eeac784614ab288
source_summary_hash: b9af048a7897db9a80b37e5fd25e8e801768e203ec1f278798e767ec3e023b56
generated_at: '2026-12-13T12:41:56+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Plugins are now in public beta for all Claude Code users. Install them
  with the /plugin command
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:50+00:00'
  input_hash: 75ef4415e53fb7054f4d00b400a5fef8836d03f716fa52c904ebfdf143524572
---

# Customize Claude Code with plugins

Claude Code introduces plugins (public beta) that bundle slash commands, subagents, MCP servers, and hooks into a single installable unit via the /plugin command. Plugins can be toggled on and off to control system prompt context. They are shared through plugin marketplaces; a hosted marketplace requires only a git repository or URL plus a correctly formatted .claude-plugin/marketplace.json file. The post covers use cases such as team-wide standards and shared workflows, along with community marketplace examples.

## Practical use

Learn how to install and toggle plugins with /plugin, add marketplaces with the /plugin marketplace add command, and how teams can standardize processes like code review and testing through plugins.

## Evidence and limitations

The feature was in public beta at the time, and the post is official product documentation, so specific command behavior should be verified against official docs. Third-party marketplaces and plugin counts mentioned reflect the community state at that time.

[Source](https://claude.com/resources/articles/claude-code-plugins)
