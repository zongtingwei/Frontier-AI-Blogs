# How Runway is directing 60+ media models from one brief with Claude

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

Runway uses Claude as the reasoning layer for Runway Agent and Runway Ads, with skills written by internal Technical Artists encoding creative expertise so Claude can read a brief, pick the right model and prompting approach for each shot from 60+ media models, and generate or regenerate to quality standards. The company reports that in the four weeks after Claude Sonnet 5.5 became the default reasoning layer, weekly Agent tasks rose about 23% at the same user scale, and the share of video sessions producing complete multi-shot films has risen about 20% since July. Runway Ads defaults to Claude Opus 5.5, connects to Meta, Google, TikTok, and LinkedIn accounts, reads ad performance data to generate new ad variants and measure results; for its own marketing, Runway says weekly ad output grew from 77 to about 900, ROAS doubled, conversion rose 34%, and cost per subscription fell 41%.

## Practical use

Shows how to combine a reasoning model with domain skill files to orchestrate multiple generative media models, keep consistency across tools, and feed ad performance data back into creative production—useful for teams building creative agents or automated ad pipelines.

## Evidence and limitations

All results are company-reported—including the 23% task growth, ~20% multi-shot share increase, 2x ROAS, 34% conversion lift, 41% cost reduction, and attribution of over $100M in annual recurring revenue—with no independent audit or controlled-experiment details. Runway Ads entered beta in September and launched in October, reflecting its status at the time; safety review is run by Runway itself on every prompt and output, and Claude's refusal-rate performance is based on Runway's own comparison against alternatives it tested.

[Source](https://claude.com/customers/runway)
