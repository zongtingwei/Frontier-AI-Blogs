# Set spend limits on your sessions in Claude Managed Agents

Source: https://claude.com/changelog/managed-agents-session-spend-limits

You can now leave a Claude Managed Agents session running without an open-ended bill. Set a budget, a hard cap on spend at list rates, and a session that reaches it pauses with the `budget_reached` stop reason instead of starting new model requests.

A session can also have an advisor, a model at least as capable as the agent's own that the primary thread consults mid-turn, at moments like planning or a final review. Consultations bill at the advisor's rates.

Choose where inference runs with `inference_geo`, per agent or per session, and any skills in a mounted repository's `.claude/skills` folder are discovered at session start.
