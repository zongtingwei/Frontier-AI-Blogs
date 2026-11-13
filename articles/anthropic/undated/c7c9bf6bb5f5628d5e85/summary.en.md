---
article_id: c7c9bf6bb5f5628d5e85
source_content_hash: 71a1db82672a7b6bada7e16e74c044ed572b25ea2db5bfddedb8de600a387643
source_summary_hash: 152ab130890aa0268d98b3910603ef09487ab15684258b62137ede70083f34cc
generated_at: '2026-11-13T15:29:55+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Claude 3 Opus produces arguments that don't statistically differ in
  their
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:37:02+00:00'
  input_hash: 54e5c9f78ba0d4e67faf3b725f1635d9dee95277c32fd107511eea614f57033b
---

# Anthropic Report: Measuring the Persuasiveness of Language Models

The report presents Anthropic's method for evaluating language-model persuasiveness: participants rated support for a relatively unpolarized emerging policy issue, such as regulating emotional AI companions, on a 1–7 scale, read an approximately 250-word argument in favor, and rated it again, with the change measuring persuasion. Claude 3 Opus's arguments did not differ statistically significantly from human-written arguments in changing participants' views, although human arguments were slightly more persuasive; persuasion scores also increased across successive model generations. The report discusses ethical and experimental-design limitations and releases the experimental data.

## Practical use

It provides a concrete single-turn evaluation design based on before-and-after attitude ratings and a comparison of Anthropic model generations as of April 2024. Researchers can reuse the public data and build similar evaluations.

## Evidence and limitations

The experiment covers only short written arguments in single-turn interactions on relatively unpolarized issues, so it cannot fully represent real-world persuasion. The report explicitly considers real-world studies of persuasion risks from AI-generated misinformation ethically infeasible, preventing direct extrapolation to actual misuse.

[Source](https://www-cdn.anthropic.com/files/4zrzovbb/website/5f5bf833a83e4c85550768e8b16ff282f268d7a3.pdf)
