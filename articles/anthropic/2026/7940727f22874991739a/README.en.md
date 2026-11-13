# TASTE: Can AI Models Judge AI Safety Research Proposals?

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-28

The article introduces TASTE, a benchmark that measures hard-to-verify research judgment by comparing model selections of research proposals against senior researchers' preferences. Through discussing disagreements, filtering for high-confidence labels, and using proposal pairs with large score gaps, the study built 92 pairwise comparisons and estimated human agreement at 77%. The official report says Fable 5 reached 60% in the standard comparison setting, still below the human reference, suggesting a gap remains in automating research-topic judgment for safety research.

## Practical use

Provides a reference for research-proposal review benchmarks, especially showing how discussing disagreements and confidence filtering can improve consistency of subjective preference labels.

## Evidence and limitations

Preference agreement does not equal actual research value or success; proposals were model-generated and the data was filtered and limited in size. The 77% figure was estimated via sampling across reviewers; direct joint scoring covered only 50 pairs.

[Source](https://alignment.anthropic.com/2026/taste)
