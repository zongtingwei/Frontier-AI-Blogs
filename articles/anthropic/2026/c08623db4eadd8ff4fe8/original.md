# Claude Sonnet 5

Source: https://claude.com/changelog/claude-sonnet-5

Claude Sonnet 5 (`claude-sonnet-5`) is the most agentic Sonnet model yet, with substantial gains over Sonnet 4.6 in reasoning, tool use, coding, and knowledge work.

Its performance is close to Claude Opus 4.8 at a lower price. It launches at introductory pricing of $2 per million input tokens and $10 per million output tokens through August 31.

It is available on all plans. It is the default model on Free and Pro, and Max, Team, and Enterprise users can select it.

If you are migrating from Sonnet 4.6:

- Sonnet 5 has a 1M token context window and 128K max output tokens.
- Adaptive thinking is on by default.
- Manual extended thinking with `budget_tokens` is removed and returns a 400 error.
- Non-default `temperature`, `top_p`, or `top_k` values return a 400 error.
- A new tokenizer produces about 30% more tokens for the same text.
