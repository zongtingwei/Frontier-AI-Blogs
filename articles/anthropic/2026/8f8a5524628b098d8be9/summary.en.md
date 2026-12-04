---
article_id: 8f8a5524628b098d8be9
source_content_hash: 5f38728fd28f01e6519cb8b508adf4b11b1e0de16976c35de63d6f31b19cca45
source_summary_hash: 9241c65deb8b3c93f8e6ca0476f5c0a39794439bfd97ef56c89fd8ef067e983f
generated_at: '2026-12-04T12:16:32+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: It's a guided setup that teaches auto mode about your environment
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:33+00:00'
  input_hash: 49b64279affefb30e832641b9bb16682cb2b4c74e2cd0c5297670608f694e020
---

# /auto-mode-setup expands to multiple cloud platforms

The blog states that /auto-mode-setup then worked in sessions on Amazon Bedrock, Google Cloud, and Microsoft Foundry, behind the Claude apps gateway, and with telemetry disabled. This guided setup reads the project and its recent sessions, then drafts autoMode.environment entries telling the classifier which repositories, buckets, and domains are trusted. After the draft is accepted, Claude Code writes it to ~/.claude/settings.json.

## Practical use

This reduces manual environment-trust configuration and extends the auto mode setup workflow to additional cloud deployments and sessions with telemetry disabled.

## Evidence and limitations

The system generates a draft from the project and recent sessions, and the user must still accept it. The original does not report draft accuracy or the security-review outcome for these trust entries.

[Source](https://claude.com/changelog/auto-mode-setup-on-cloud-providers)
