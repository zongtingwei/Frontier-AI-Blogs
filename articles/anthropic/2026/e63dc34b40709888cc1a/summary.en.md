---
article_id: e63dc34b40709888cc1a
source_content_hash: bbac4bb5af8869d616e954e33e3cb6dc983fedacaaa64ad6f5ccc0276979a38d
source_summary_hash: e525f5b1cd389093ad10c985ab9fc7121f69ac47f028b4516493b970c0a05afc
generated_at: '2026-12-04T12:15:57+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Monitor runs a command in the background and feeds each output line
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:15:59+00:00'
  input_hash: 9eeed2d31582b724a333094bf6ffc2b45aa8c436a46da9de1667268a34af5159
---

# Monitor Tool Support Expands to Three Cloud Platforms

The blog announced that the Monitor tool and plugin monitors worked on Amazon Bedrock, Google Cloud, and Microsoft Foundry, including when telemetry or nonessential traffic was disabled. Monitor ran a command in the background and fed each output line back to Claude, allowing it to wait for a build or deployment and respond when something happened instead of sleeping and checking back; long foreground sleeps were also blocked in those setups. Claude Code 2.1.310 or later was required.

## Practical use

Users could continuously track build and deployment output and let Claude proceed in response to actual events rather than repeated timed checks.

## Evidence and limitations

The announcement covered functionality only in the stated cloud environments and version. It provided no reliability, latency, or cost testing and did not establish support on other providers.

[Source](https://claude.com/changelog/claude-code-monitor-on-cloud-providers)
