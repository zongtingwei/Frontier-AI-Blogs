---
article_id: e47aeff63ebd23424641
source_content_hash: ec5d4201df1c01693f9038bc7a1589cd18ee74d1dcafe79fd841b8cfa7393f05
source_summary_hash: b64c273446dd6dd445cdfd6a7d325ffbfb63765cc59c1c6086863be5f7be035d
generated_at: '2026-11-16T11:33:55+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Hovering over either the badged label value or the additional count
  icon will display additional applied labels
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:33:55+00:00'
  input_hash: e1e95b01a0e7e10ada23e4a16ec9585fb55a7b988163d1cd381118a0065a521d
---

# Google Drive displays data classification labels across more web views

The blog introduced direct display of file classifications in Drive's web Home, My Drive, Shared Drives, and search results, reducing the need to open files or their details. When a badged list field exists, the applied value of the highest-ranked label is displayed alongside an additional-label count where relevant; if only classification labels without badged lists are present, the highest-ranked label's name appears, with hovering revealing more labels and clicking opening the Labels section in file details.

## Practical use

Helps users identify classification status while browsing or searching files and open label details to inspect other applied labels.

## Evidence and limitations

Only options from badged lists display as values within Workspace surfaces; labels without such lists display their names. The update has no separate administrator control, and classification labels are limited to the Workspace editions listed in the announcement; the source does not describe new automatic classification or permission-enforcement capabilities.

[Source](https://workspaceupdates.googleblog.com/2025/11/data-classification-labels-visible-google-drive.html)
