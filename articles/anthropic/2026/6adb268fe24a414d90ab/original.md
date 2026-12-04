# Fast mode for Claude Opus 4.8 ends on November 30

Source: https://claude.com/changelog/fast-mode-opus-4-8-removal

Fast mode for Claude Opus 4.8 ends on November 30, 2026. After that, requests to `claude-opus-4-8` with `speed: "fast"` return an error, so any app sending them will start failing unless it changes.

To keep using fast mode, change the model to `claude-opus-5-5` and leave `speed: "fast"` as it is.
