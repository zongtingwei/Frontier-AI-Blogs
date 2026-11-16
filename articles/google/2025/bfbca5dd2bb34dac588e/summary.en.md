---
article_id: bfbca5dd2bb34dac588e
source_content_hash: 5b7bd866fb18c82fe1ee7ff3c197c0f060261a8e0281a7d04b907aa313460724
source_summary_hash: cc28f35a33f71c051e24558c16729fc1d89ae06e53b4e5e606efb295b69d035a
generated_at: '2026-11-16T11:38:17+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: developers can add client-side input validation to Chat apps and add-ons.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:38:18+00:00'
  input_hash: dc7de443111d68c87a316c24a1b248958fd2b9171f5af7a15146fa7cf6e0c15d
---

# Workspace add-ons and Google Chat cards add client-side form validation

The blog announced that Workspace add-on and Chat app developers could add client-side input validation, using the Action API to require fields in date-time pickers, multi-select menus, dropdown menus, and text inputs. Text inputs could also use the Validation API to check type, format, and length, with example types including text, integers, decimals, email, and emoji. The announcement stated that the feature was already available to Rapid and Scheduled Release domains for all Workspace customers, with no administrator control.

## Practical use

Developers can flag missing fields and formatting errors before form submission and configure explicit input rules for card interactions.

## Evidence and limitations

The source described client-side validation capabilities without quantitative results on error reduction or user experience improvements, and it did not describe server-side validation behavior.

[Source](https://workspaceupdates.googleblog.com/2025/02/add-form-field-validation-to-add-ons-and-chat-apps.html)
