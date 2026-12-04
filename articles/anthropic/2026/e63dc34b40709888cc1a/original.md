# The Monitor tool is now supported on Amazon Bedrock, Google Cloud, and Microsoft Foundry

Source: https://claude.com/changelog/claude-code-monitor-on-cloud-providers

The Monitor tool and plugin monitors now work on Amazon Bedrock, Google Cloud, and Microsoft Foundry, and when telemetry or nonessential traffic is disabled.

Monitor runs a command in the background and feeds each output line back to Claude, so it can wait on a build or a deploy and respond when something happens, instead of sleeping and checking back.

Long foreground sleeps are blocked in those setups too. You'll need Claude Code 2.1.310 or later.
