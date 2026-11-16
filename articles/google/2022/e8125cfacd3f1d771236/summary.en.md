---
article_id: e8125cfacd3f1d771236
source_content_hash: 5b42f4a912a59efa64aeef0bd25d1805351fd4132a85e464081857985795fc1f
source_summary_hash: d657432d2e453206a13a08e1a24ed8b56bccb566892eb96942cb7598fdaadf39
generated_at: '2026-11-16T11:52:35+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We’re now adding several new features to the IDE to help achieve functional
  parity
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:52:35+00:00'
  input_hash: 6d52c0a643156eea98f8536c6acf6979658ceb33a0ea9ee14e76e2eeb8dbd41c
---

# Additional Functionality for the Apps Script Integrated Development Environment Script Editor

The redesigned Google Apps Script IDE added four features to approach parity with the legacy IDE: Script Properties, Add-on Testing, Time Zone Setting, and Rhino Debugging. The new editor can create, edit, and delete up to 50 script properties, test add-ons, set the script and execution time zone, and debug Rhino subroutines in the V8 debugger; incompatible code produces a warning.

## Practical use

Useful for Apps Script admins and developers moving to the new IDE while retaining script configuration, add-on testing, time-zone management, and legacy Rhino-debugging workflows.

## Evidence and limitations

Rhino debugging is compatibility support in the V8 debugger and does not mean the code has been migrated to V8; incompatible code still generates a warning. The features were enabled by default but rolled out gradually, and the blog provides no coverage or migration-success measurements.

[Source](https://workspaceupdates.googleblog.com/2022/04/apps-script-integrated-development-enviornment-improvements.html)
