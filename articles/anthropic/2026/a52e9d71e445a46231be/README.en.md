# How Claude is accelerating protein design and analytical chemistry

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-18

The blog reports two Anthropic experiments. In the first, Mythos Preview and Opus 4.8 in Claude Science autonomously designed protein minibinders against 15 targets, succeeding on 14; in multi-target mode their hit rates were 26.7% and 22.6%, and Mythos Preview reached 35.1% in single-target mode, above the typical 10-15%. Wet-lab validation was independently performed by Adaptyv Bio and Twist Bioscience, yielding 354 confirmed binders. In the second, Claude Opus 5 analyzed raw NMR and LC-MS files from a contract lab with only a two-sentence prompt, completing analyses in 23 and 19 minutes; hydrogen counts differed from lab results by no more than 0.08 ¹H, and purity was 96.4% versus the lab's 96.33%.

## Practical use

Useful for understanding the actual performance of AI models in de novo protein binder design and routine chemical analysis (NMR/LC-MS data interpretation), including experimental setup, compute scale (up to 2,500 H100 hours per target), and publicly available prompts and datasets; the chemistry section also provides concrete steps readers can try themselves.

## Evidence and limitations

Results are self-reported by Anthropic; wet-lab validation came from third-party labs but broader characterization is still needed to confirm hit rates and affinity. None of 90 designs against MBP were confirmed to bind; protein minibinders are not a standard drug modality and high-affinity binders are only a first step in drug development; the reason Opus 4.8 succeeded on TNFα while Mythos Preview failed is unclear.

[Source](https://www.anthropic.com/research/Claude-accelerates-protein-design)
