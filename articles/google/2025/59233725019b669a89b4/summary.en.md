---
article_id: 59233725019b669a89b4
source_content_hash: 121c13ba7ffc762e39f8095cd1b4bff35610e6cc13d1e657c38ffc49a05f21a2
source_summary_hash: 7d259aeb8d583237092945bd65568b009ff2bd92ad98eb97e1b2f6267edbe0b3
generated_at: '2026-11-16T11:34:16+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Previously, you could only share audio from the specific tab you were
  presenting.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:34:17+00:00'
  input_hash: d141846f3c745971e5373683846a4416620fbfba9624bcc48ed22e4821a02c84
---

# Google Meet adds device audio sharing for windows and entire screens

The blog introduced an expansion of Google Meet audio sharing from individual browser tabs to specific windows or entire screens, enabling presentations with sound from media players and third-party presentation software. The feature was off by default and required users to enable device audio sharing when presenting, with an additional operating-system permission on first use in macOS. It was available to Rapid Release domains at the time, with full rollout to Scheduled Release domains planned from January 13, 2026, taking one to three days for visibility, across all Workspace customers, Individual subscribers, and personal accounts.

## Practical use

The feature supported playing local videos or presenting application audio during meetings; the post recommended setting Meet audio output to the system default device for a smooth experience.

## Evidence and limitations

Requirements were macOS 14.2 or later or Windows 11 or later, plus Chrome 142 or later. Users whose audio was merged across devices through adaptive audio could not use the feature, but could still share Chrome tab audio. Administrators could control screen sharing overall but could not toggle this feature separately, and the post provided no evaluation of echo-removal performance.

[Source](https://workspaceupdates.googleblog.com/2025/12/share-devices-audio-when-presenting.html)
