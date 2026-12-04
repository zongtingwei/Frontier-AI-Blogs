# /auto-mode-setup is now supported on Amazon Bedrock, Google Cloud, and Microsoft Foundry

Source: https://claude.com/changelog/auto-mode-setup-on-cloud-providers

`/auto-mode-setup` now works in sessions on Amazon Bedrock, Google Cloud, and Microsoft Foundry, behind the Claude apps gateway, and with telemetry turned off.

It's a guided setup that teaches auto mode about your environment: it reads your project and your recent sessions in it, then drafts the `autoMode.environment` entries that tell the classifier which repos, buckets, and domains you trust.

Accept the draft and Claude Code writes it to `~/.claude/settings.json`, which saves writing those entries by hand.
