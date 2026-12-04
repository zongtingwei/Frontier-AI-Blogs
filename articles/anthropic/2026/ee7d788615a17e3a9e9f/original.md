# Claude Opus 4.8

Source: https://claude.com/changelog/claude-opus-4-8

Claude Opus 4.8 (`claude-opus-4-8`) is a step up from Opus 4.7 in coding, reasoning, agentic skills, and practical knowledge work. Pricing is unchanged at $5 per million input tokens and $25 per million output tokens.

For developers:

- The context window is 1M tokens by default on the Claude API, Amazon Bedrock, and Google Cloud, and 200K on Microsoft Foundry. Output runs to 128K tokens.
- The effort parameter defaults to `high` on every surface, including Claude Code and the Messages API.
- The minimum cacheable prompt length drops to 1,024 tokens.
- As on Opus 4.7, a non-default `temperature`, `top_p`, or `top_k` gets a 400 error.

In claude.ai and Cowork, a new control next to the model selector lets you choose how much effort Claude puts into a response. It is available on all plans.
