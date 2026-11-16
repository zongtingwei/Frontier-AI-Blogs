---
article_id: 0d57dceff715b9f7469a
source_content_hash: c962cb3eac066061dcdfff4a5137c900ff076db1008fafda07959938eb5aa7f4
source_summary_hash: f65451ad92e3e101235f30e821d79b18f70c442cd2345a0729297b56ba24dd99
generated_at: '2026-11-16T13:03:29+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: App Engine’s auto scaling can automatically add or remove instances
  in line with traffic volume
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:03:29+00:00'
  input_hash: 81ec5dfe3f4763caf673a8552c86a1383f5875be3b3b204ccd00b0da7fb6764e
---

# How App Engine Powered Super Mario Run

The blog describes how Nintendo and DeNA rebuilt the backend for the worldwide launch of Super Mario Run. In less than six months, the team adopted Google App Engine, used automatic scaling, and completed a Google Cloud Datastore test at three million accesses per second. The game launched in 150 countries, exceeded 40 million downloads in its first four days, and was reported to have launched without downtime.

## Practical use

The case offers a reference for combining managed services, capacity estimation, load testing, and automatic scaling when releasing a mobile application under extreme traffic expectations, with BigQuery planned for later log analysis.

## Evidence and limitations

The download count, test throughput, and successful launch are company-reported figures from the official case. They do not show that every application can achieve the same results; the experience was specific to Super Mario Run’s architecture and launch conditions.

[Source](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/how-app-engine-helped-power-super-mario-run)
