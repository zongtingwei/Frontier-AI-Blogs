# Monitor Tool Support Expands to Three Cloud Platforms

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-23

The blog announced that the Monitor tool and plugin monitors worked on Amazon Bedrock, Google Cloud, and Microsoft Foundry, including when telemetry or nonessential traffic was disabled. Monitor ran a command in the background and fed each output line back to Claude, allowing it to wait for a build or deployment and respond when something happened instead of sleeping and checking back; long foreground sleeps were also blocked in those setups. Claude Code 2.1.310 or later was required.

## Practical use

Users could continuously track build and deployment output and let Claude proceed in response to actual events rather than repeated timed checks.

## Evidence and limitations

The announcement covered functionality only in the stated cloud environments and version. It provided no reliability, latency, or cost testing and did not establish support on other providers.

[Source](https://claude.com/changelog/claude-code-monitor-on-cloud-providers)
