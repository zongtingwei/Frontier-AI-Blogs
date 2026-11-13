# TASTE: A Technical Report on Evaluating AI Models' Ability to Judge AI Safety Research Proposals

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/7f0924379ad2d4bcaddf98843f6e0cfc9e6c79f1820c282038c19d73576a15be.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report introduces TASTE, The AI Safety Taste Evaluation, which it describes as the first benchmark of models' ability to assess AI safety research proposals: a Claude Opus 4.6-based scaffold used 93 human proposals from the Anthropic Fellows Program to generate 45 motivation prompts and 135 model proposals; 10 AI safety researchers from MATS and Constellation, with six months to four years of experience, independently assigned 1–5 scores on three axes and preference rankings, discussed proposals in pairs, revised judgments, and reported confidence; filtering for strong confidence, post-discussion score gaps of at least two points, and at most 10 appearances per proposal retained 92 preference pairs covering 50 proposals. Expert agreement estimated from held-out researchers' implicit preferences was 77%, compared with roughly 41–60% for most frontier models, with Fable 5 highest at 60% under maximum reasoning compute and most others near chance; discussion and confidence filtering increased label agreement with held-out researchers from 53% to 68%. Fable 5 was the only model to improve substantially with test-time compute in both evaluation settings, rising from 48% at low compute to 60% at the maximum, while failure modes included position bias and excessive attention to prompts, with hiding prompts improving performance on within-prompt pairs by an average of 17 percentage points.

## Practical use

TASTE can serve as a held-out evaluation of model judgment on AI safety research tasks that are difficult to verify, and its confidence annotation, paired discussion, and filtering by score gaps and domain expertise can inform expert-preference collection for other ambiguous tasks. Its analysis of disagreement, including the finding that 23% arose from different experience-based priors, can help improve the signal in human annotation workflows.

## Evidence and limitations

The benchmark contains only 92 pairs covering 50 proposals, with few, nonindependent data points and limited information from ablations, while its 10 annotators may not represent the broader research community. The 77% expert-agreement figure is an estimate based on held-out score comparisons that the report considers potentially low, and model results reflect evaluations at the time of the report using subjective preferences as a proxy, rather than objective validation of proposals' actual research value.

[Source](https://www-cdn.anthropic.com/files/4zrzovbb/website/dd5feddcb3b7d20aadda6af4093ac1fb0c9d419e.pdf)
