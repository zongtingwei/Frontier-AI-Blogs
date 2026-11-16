---
article_id: 8ffc2e6a4ab427f249ab
source_content_hash: 21b05d15ebe45553572efda77f96a9c4b96285e330e9a1bf400f1a1871575739
source_summary_hash: eefd66bbdaabc9a395f9be6bb4d86cd18c58c23534cdffaa79cc7aeb6a6bec3e
generated_at: '2026-11-16T11:33:25+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Compliance recording is automatic and cannot be disabled by participants
  once the recording starts.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:33:25+00:00'
  input_hash: ee94d2d8764cb1aa055e25851de38e265eb9750357933d1c3dec34c4ebe78ff9
---

# Google Meet introduces automatic compliance recording and transcription for selected users

The blog introduced Meet compliance recording: administrators could designate regulated users by organizational unit or configuration group, automatically recording and transcribing calls when they joined and storing the records in a WORM-compliant Google Cloud Storage bucket with retention policies. Administrators could choose audio only or audio and video; participants could not disable recording once started, and everyone could see a compliance badge. The materials were for compliance archiving only and were not automatically shared with attendees or attached to calendar events.

## Practical use

Useful for assessing automated retention workflows for regulated communications. The blog cited SEC, FINRA, CFTC, MiFID II, and regulatory contexts in other industries as references for configuration and archiving design.

## Evidence and limitations

The setting is off by default and applies only to users licensed with the Assured Controls or Assured Controls Plus add-on. Recordings are limited to eight hours, after which regulated users might be removed from the meeting. Breakout Room content is not recorded, and users cannot access compliance recordings; personal copies require separate recording. The feature description is not independent proof that an organization satisfies all regulatory requirements.

[Source](https://workspaceupdates.googleblog.com/2025/12/automated-compliance-recording-google-meet.html)
