---
article_id: 16e63fb25eceb430ed5f
source_content_hash: e06588515063a356d61fb88f381e3fdaa4436569fe3816c2814541e7901f4628
source_summary_hash: 8b0597ac66a25b86f9315a0d143b674325dfb2193a819905f0a25562c19afa45
generated_at: '2026-11-16T11:31:10+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Data loss prevention (DLP) for Google Calendar is now generally available
  to protect sensitive information
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:31:13+00:00'
  input_hash: f2519f21a1719228b87f59ea19c714fe506a9d4609c02ac58978f7e1c9a7e59a
---

# Google Calendar data loss prevention policies reach general availability

The blog announced that Google Calendar data loss prevention had moved from beta to general availability, scanning event titles, descriptions, and locations for sensitive content such as credit card or national identification numbers. Administrators could choose to audit, warn, or block creation and updates, with rules applied according to the organizational unit of the event organizer or calendar owner. The web interface provided pop-up feedback; blocked meeting updates on Android, iOS, or through the Calendar API triggered an email explaining the violation.

## Practical use

The feature supports incorporating sensitive information checks into meeting invitation workflows, with logging, warnings, or blocking configured to suit organizational needs.

## Evidence and limitations

The feature was off by default, could be enabled by organizational unit or group, and had no end-user setting. Eligible editions were Enterprise Standard/Plus, Education Fundamentals/Standard/Plus, Enterprise Essentials, and Frontline Standard/Plus. Gradual rollout started June 3, 2026, with up to 15 days for visibility. The text reported no detection accuracy results.

[Source](https://workspaceupdates.googleblog.com/2026/05/data-loss-prevention-policies-for-Google-Calendar-now-available-in-GA.html)
