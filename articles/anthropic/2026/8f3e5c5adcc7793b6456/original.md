# Fast mode for Claude Opus 5.5 leaves research preview

Source: https://claude.com/changelog/fast-mode-opus-5-5-leaves-research-preview

You can now use fast mode with Claude Opus 5.5 without asking for access. The research preview is over for this model, so the `fast-mode-2026-02-01` beta header is no longer needed, though nothing breaks if your code still sends it.

The Start, Build, and Scale usage tiers each get a default fast mode rate limit for Opus 5.5. Opus 5.5 fast mode also reaches Claude in Microsoft Foundry, for deployments hosted on Azure.

On Claude Opus 5 and Claude Opus 4.8, fast mode is still a research preview, so keep the beta header on requests to those two models.
