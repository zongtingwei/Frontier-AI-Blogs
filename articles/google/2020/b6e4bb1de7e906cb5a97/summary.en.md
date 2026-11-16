---
article_id: b6e4bb1de7e906cb5a97
source_content_hash: 6f9640ca326be58e7788692da838206cd5964bf4a45585a5a2c9e6b756d4feda
source_summary_hash: 2e67aebb0259650be273f83b949af8aec04fe178192cb7c006ce43507a102b85
generated_at: '2026-11-16T11:53:04+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: allows an admin to programmatically sign a user out of all web and
  device sessions
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:53:07+00:00'
  input_hash: e786a3eebe41a8dff0dd24277655e3c5d94ba42f58568f9786ef92c129488c70
---

# New APIs to Sign Out Users and Turn Off 2-Step Verification

The blog adds two endpoints to the Admin SDK Directory API: signOut lets admins programmatically sign a user out of all web and device sessions, useful when users leave the organization, a device is lost, or a user forgot to sign out of a shared device; twoStepVerification/turnOff programmatically disables 2-Step Verification and removes all 2SV methods on the account. The turnOff call may fail due to other policies such as the Advanced Protection Program or enforced 2SV. Both actions were previously available in the Admin console; the launch exposes them via API for automated offboarding workflows.

## Practical use

Admins can integrate user sign-out and 2SV disabling into automated offboarding workflows without manual console operations.

## Evidence and limitations

Google does not recommend using signOut to periodically force re-login; the Google web session control feature suits that use case; turning off 2SV can fail with an error under policies like Advanced Protection Program or enforced 2SV.

[Source](https://workspaceupdates.googleblog.com/2020/08/new-api-sign-out-2-step-verification-google.html)
