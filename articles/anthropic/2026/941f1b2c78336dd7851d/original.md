# A mod can now let read-only tool calls through and ask a person about the rest

Source: https://claude.com/changelog/claude-code-mods-read-only-check

A mod's `tool.check` event now has `e.isReadOnly`, set when the tool reports the call as read-only, so a hook can now let those calls through and ask about the rest.

Its answer can also carry `decider: "person"`: only the permission dialog or a host's callback can then approve the ask, and where nobody can be asked the call is refused with the mod's reason.

`settings.read` hooks now receive each settings layer and can rewrite the merged settings, so a managed mod can make an organization's setting a ceiling. And when a plugin that runs first skips one of your mod's hooks, the transcript says so, naming the event and the plugin.
