# Thinking summaries no longer stream on Claude Opus 5.6 and Claude Sonnet 5.6

Source: https://claude.com/changelog/thinking-summaries-no-longer-stream

[Thinking summaries](https://platform.claude.com/docs/en/build-with-claude/thinking#summarized-thinking) are no longer streamed on Claude Opus 5.6 and Claude Sonnet 5.6. Each summary arrives when its thinking block finishes, and response text still streams.

If your app streams thinking to show progress, you can show a streamed token count (beta) instead. Earlier models don't change.
