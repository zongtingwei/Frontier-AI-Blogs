---
article_id: afb5a1baaaa7f765d3a2
source_content_hash: 724c19bc76f6e8fe381fd13f57cb2b8c53b1fc349cbab76a6e2866b1e73f322f
source_summary_hash: 0d0071826bbb16d20d0d0a989f28d553a5c55c56bdb5b17bdf0edef4630acdb0
generated_at: '2026-11-13T10:41:09+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the updated computer use tool lets Claude take several actions per
  turn instead of one per model call
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:06+00:00'
  input_hash: 6a74293a03ebcccbad17de421f955bd36db93f087cce2c25deb6b8a6a26f9409
---

# Build production agents with computer use, the Skills API, and the Files API

The article announces that the computer use tool, Skills API, and Files API were generally available on the Claude Platform, alongside a new browser tool that locates elements using both screenshots and page structure. Computer use supports multiple actions per turn; the Skills API manages versioned skills and runs them in sandboxes, and the Files API supports file reuse, automatic expiration, and 1 TB of storage per organization. A claims-processing walkthrough shows how the three work together, citing user feedback that the longest process dropped from 32 minutes to 13 minutes and per-task costs for tested processes fell about 30%.

## Practical use

Offers a combined design reference for workflows that must operate software without APIs: store inputs and outputs as files, encode team conventions in skills, and use browser actions for external system steps.

## Evidence and limitations

The efficiency and completion figures are user self-reports for specific processes and cannot be generalized as universal success rates. HIPAA workload eligibility is conditional on a BAA, and feature availability differed across cloud platforms at the time.

[Source](https://claude.com/resources/articles/computer-use-skills-api-files-api)
