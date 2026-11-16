---
article_id: d15bec1120b9096ecdda
source_content_hash: df4a417d1409671beb592dc9cba61354a7f84a40f2f20b69310b9e45b32c97f7
source_summary_hash: 4e23bb57131091c9e72290503f2a64edc3b5645d4dc89462117e11d470e34dfe
generated_at: '2026-11-16T11:09:50+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: users can reference multiple values in a single list parameter by selecting
  a grid range in a sheet
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:09:50+00:00'
  input_hash: 809c05f2a77680c74b54ff99dd9e9fbd5e1e99b9a3aaf04f672acdbe8e2d5dd8
---

# Connected Sheets adds list parameters and column aliasing

The blog introduces two Connected Sheets improvements: list parameters let users reference multiple values in a single list parameter by selecting a grid range in a sheet, with each cell acting as a unique value, enabling collaborators to apply advanced filtering via dropdowns or in-sheet selection without modifying the underlying query; column aliasing lets users create aliases for BigQuery column names within the Connected Sheet, substituting presentation-ready labels without altering the underlying database reference, with formulas and inputs accepting either alias or original name.

## Practical use

Data admins can configure input sheets so non-technical users can self-serve filtered insights; column aliases improve readability of cryptic database column names for broader audiences in reports and shared analyses.

## Evidence and limitations

Neither feature has admin or end-user settings; rollout was already underway with expected completion by August 15, 2026; available to all Google Workspace customers and users with personal Google accounts.

[Source](https://workspaceupdates.googleblog.com/2026/08/new-usability-features-connected-sheets-google.html)
