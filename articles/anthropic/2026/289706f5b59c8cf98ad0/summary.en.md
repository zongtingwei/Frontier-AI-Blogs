---
article_id: 289706f5b59c8cf98ad0
source_content_hash: c231065af17872739ab0357c1616f800074ad65e1aec769357903704dfc381a8
source_summary_hash: f1261f6439f6ae757727a1d5b41a87fe7b8b7e43e8fd9f08c240fb14fe183b65
generated_at: '2026-12-04T12:17:06+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Claude Enterprise organizations can retrieve the transcripts, in beta
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:06+00:00'
  input_hash: 22bc670274a7eba71db0cfd7ac416c484974d3e5e45ba530b3c4b0b2a503d4f1
---

# Compliance API access to cloud-based Cowork session transcripts

Cowork sessions started on claude.ai web or mobile became available through the Compliance API, allowing Claude Enterprise organizations to include them in audit processes as a beta capability. GET /v1/compliance/apps/sessions/remote lists sessions, while the messages endpoint with a session_id returns one transcript; an existing Compliance Access Key works with the read:compliance_user_data scope.

## Practical use

Compliance teams can use their existing access key to retrieve eligible Cowork sessions and individual transcripts, extending audit coverage to web and mobile activity.

## Evidence and limitations

The announcement explicitly covers only sessions started on web or mobile and was a beta for Claude Enterprise organizations. It does not specify retention periods, retrieval latency, or coverage of sessions from other sources.

[Source](https://claude.com/changelog/compliance-api-cowork-cloud-sessions)
