---
article_id: 9e5e9682128d06c87f34
source_content_hash: e244c6f87f86a9a13e955232430c38328998de1d9c2f8680cf17638a23a92c0d
source_summary_hash: b34c6fe9ba2663129f0c4b792f46640be449aa90f58b468f98f3fbcaf72e2d26
generated_at: '2026-12-14T12:42:18+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: more than 80% of the code we merge into Anthropic's codebase was authored
  by Claude
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-14T12:43:11+00:00'
  input_hash: c859e5518e30c462de56449e63e80679675534e214dcf9131ab6ef6bc2f59d88
---

# When AI builds itself: Anthropic on the progress and risks of recursive self-improvement

The blog argues AI is accelerating AI development itself and discusses the promise and risks of recursive self-improvement. External evidence includes METR's finding that the length of tasks models can complete independently is doubling at an accelerating rate, and SWE-bench and CORE-Bench going from low scores to saturation in about two years. Internal data shows that as of May 2026, over 80% of code merged into Anthropic's codebase was authored by Claude, per-engineer merged code volume reached 8x the 2024 level, and a 130-person internal survey gave a median estimate of 4x output. The post also reports models improving training-code acceleration tasks from about 3x to about 52x, weak-to-strong supervised research agents recovering 97% of the performance gap, open-source task session success rates rising to 76%, and proposes three future scenarios plus mechanisms for verifiable slowdown or pause.

## Practical use

Provides public benchmarks and company-internal data, charts, and methodology notes (including measurement limitations in footnotes) on AI-assisted AI R&D, useful for understanding trends in recursive self-improvement, changing human roles (execution to review to direction-setting), and the feasibility of globally coordinated slowdown mechanisms.

## Evidence and limitations

The data largely come from Anthropic's self-reported internal metrics and employee subjective estimates; the authors acknowledge lines of code is an imperfect measure that overstates real efficiency, and self-reported productivity gains may be inflated (citing METR research). External benchmarks reflect the reporting time point, projections like multi-week tasks by 2027 are trend extrapolation rather than empirical results, and the research-judgment evaluation used 129 human-selected poor decision snippets rather than a matched comparison; the three future scenarios are speculative analysis, not guarantees.

[Source](https://www.anthropic.com/institute/recursive-self-improvement)
