---
article_id: 9f45172e79a0ef89571d
source_content_hash: 326a940ff6f23552ebd595b69891fb9214b7d502b6481e06109b6e07061e130b
source_summary_hash: 6dedb16242717613d8f91b65893dc445da6533814548c3db2aa477559d38a495
generated_at: '2026-12-22T05:58:23+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: adds a short note to the system prompt that tells Claude Opus 5.6
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T05:59:48+00:00'
  input_hash: f5cc8bea1ee14e57c93d45c7353ea4b276e81f62ba368bb15eb83ea6812290ea
---

# Better time estimates in Claude Opus 5.6 and Claude Sonnet 5.6

The Claude API adds a note to the system prompt telling Claude Opus 5.6 and Claude Sonnet 5.6 their own writing speed, so the models' estimates of how long their work will take are closer to actual elapsed time. The feature was enabled in the Claude API and cloud platforms at the time of the announcement.

## Practical use

Shows a concrete way to improve models' self-assessed time estimates via the system prompt, useful for developers planning long tasks through the API.

## Evidence and limitations

It is a brief update note with no data quantifying the improvement in estimate accuracy, and feature status reflects the blog's publication date.

[Source](https://claude.com/changelog/better-time-estimates)
