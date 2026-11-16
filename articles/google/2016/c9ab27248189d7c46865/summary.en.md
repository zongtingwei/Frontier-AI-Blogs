---
article_id: c9ab27248189d7c46865
source_content_hash: ee768b087f5f45eb38f65b88edd568b781bda5ad1e866c33887a5cd735e8517f
source_summary_hash: d86ae2d94ffed5374394d8fb6d31c54da3243dca2aaf9f41b8ed3be048ea09e0
generated_at: '2026-11-16T12:44:08+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: set the maximum number of times a calculation with a circular reference
  can take place
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:10+00:00'
  input_hash: 50932f297c76a9cb804ae183042619d45a74f129be31c57d08a4983c93ea9b5a
---

# New Iterative Calculation Settings and More in Google Sheets

The blog announced a new iterative calculation setting in Sheets on the web (File > Spreadsheet settings > Calculation > Iterative calculation) that lets users set the maximum number of times a calculation with a circular reference can run, plus a 'convergence threshold' that stops calculations when successive results differ by less than the threshold. The same week also brought two improvements: a Sheets Android UI update for right-to-left language users, and menu search in Sheets on the web, similar to Google Docs and Slides.

## Practical use

Users building models with circular references (such as recursive budgets) can control iteration counts and convergence criteria to avoid errors; RTL-language users and those who prefer menu search gain usability improvements.

## Evidence and limitations

The iterative calculation setting launched to Rapid release first, with Scheduled release on January 9, 2017; gradual rollout means visibility could take longer than 3 days.

[Source](https://workspaceupdates.googleblog.com/2016/12/new-iterative-calculation-settings-and.html)
