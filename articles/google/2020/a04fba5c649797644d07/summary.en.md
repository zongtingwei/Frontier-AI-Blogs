---
article_id: a04fba5c649797644d07
source_content_hash: 9d409d9d22211ccd6891f90a14fa08cf1ad6833af56bcea521d8ede4e3689c1b
source_summary_hash: 98601de2a19cee0309433687d18d9b4ca2d1b9fe9047221f4f5d36b80802e2c0
generated_at: '2026-11-16T12:56:03+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: OAuth 2.0 authentication support for Google Calendar Interop with Microsoft
  Exchange Online
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:56:03+00:00'
  input_hash: aebdaed7095ccd7b18b0a37cad5ee0e2cb00326632a8728a8add3418aa217cb1
---

# Update Calendar Interop Authentication with OAuth 2.0 to Continue Microsoft 365 Interop

The blog announces OAuth 2.0 authentication support for Google Calendar Interop with Microsoft Exchange Online (Microsoft 365). Because Microsoft planned to stop supporting Basic Authentication for Exchange Online access on October 13, 2020, customers using the feature must set up OAuth 2.0 in the Admin console by that date to avoid disruption; on-premise Exchange implementations are not affected. The feature rolled out gradually starting June 23, 2020, available to all G Suite customers, with no end-user changes.

## Practical use

Alerts admins using Calendar Interop to the deadline, the manual migration requirement, and the setup path to avoid calendar sync disruption.

## Evidence and limitations

The deadline and authentication requirements are based on Microsoft's announcement at the time; applies only to Exchange Online, not on-premise Exchange.

[Source](https://workspaceupdates.googleblog.com/2020/06/google-calendar-interop-oauth-exchange-online.html)
