# Improve coding agents’ performance with Gemini API Docs MCP and Agent Skills.

Source: https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-docsmcp-agent-skills

# Improve coding agents’ performance with Gemini API Docs MCP and Agent Skills.

Agents can generate outdated Gemini API code because their training data has a cutoff date. We built two complementary tools to fix this.

The [Gemini API Docs MCP](https://ai.google.dev/gemini-api/docs/coding-agents#mcp-setup) (https://gemini-api-docs-mcp.dev) connects your coding agent to the current Gemini API documentation, SDKs and model information via the Model Context Protocol. This ensures that your coding agent has access to the most up-to-date APIs and code and builds with the most optimal configuration settings.

The [Gemini API Developer Skills](https://ai.google.dev/gemini-api/docs/coding-agents#available-skills) adds best-practice instructions, resources-links and patterns to guide the agent toward current SDK patterns.

While each tool independently improves your workflow, using them together unlocks their full potential. Our evals show that combining MCP and Skills leads to a 96.3% pass rate on our eval set, with 63% fewer tokens per correct answer compared to vanilla prompting. Set up both at [ai.google.dev/gemini-api/docs/coding-agents](https://ai.google.dev/gemini-api/docs/coding-agents).

![Gemini API Skills](https://storage.googleapis.com/gweb-uniblog-publish-prod/images/gemini-api-skills-mcp.width-1200.format-webp.webp)
