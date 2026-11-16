---
article_id: 0ac66fb0af6e9b40e60c
source_content_hash: 3052311930a5bd2cade6a23b798bde0eed47295895655e2174aadfc8991d6863
source_summary_hash: 19f89f2ede438464576fd587d3db9b8940d9e734541bf6cea90023113f04cc0e
generated_at: '2026-11-16T11:31:59+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: However, if a user adds a specific source to their prompt, that source
  will be used in Gemini's response.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:31:59+00:00'
  input_hash: bc49c52de9c1fb4b7423f29cf04f42e79236540fbdcb8d227113c549ec3be632
---

# Workspace Intelligence Introduces Cross-App Context and Administrator Data-Source Controls

The blog introduced Workspace Intelligence, which used data from Gmail, Chat, Calendar, and Drive, including Docs, Sheets, and Slides, to provide Gemini with work context and reduce the need to supply background manually with each query. The system was enabled by default, and administrators could disable specific data sources at the domain, organizational-unit, or group level, with no separate end-user setting; disabling a source stopped proactive searches of it, but files or sources explicitly specified in a user’s prompt could still inform the response.

## Practical use

The announcement helped administrators distinguish automatic retrieval scope from the use of materials explicitly supplied by users and configure data-source policies for cross-app AI features.

## Evidence and limitations

Disabling a data source did not completely prevent Gemini from using content from it. Google stated that the system respected existing user access permissions and that data was not used to train generative AI models or for advertising; these were product privacy commitments, without an independent audit in the source. The announcement covered the listed Workspace editions and add-on licenses, with a rollout scheduled to start on April 22, 2026, taking one to three days.

[Source](https://workspaceupdates.googleblog.com/2026/04/introducing-workspace-intelligence-with-admin-controls.html)
