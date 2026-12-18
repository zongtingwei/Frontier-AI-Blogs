# DALL·E 2 pre-training mitigations

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-06-28

OpenAI describes three pre-training mitigations for DALL·E 2. First, a self-trained classifier using active learning filtered graphic violence and sexual content images before training. Second, because filtering amplified bias (keyword frequency for 'woman' dropped 14% versus 6% for 'man'), samples were reweighted by P(unfiltered|image)/P(filtered|image) using a CLIP linear-probe classifier, reducing the frequency shifts to 1% and -1%. Third, image memorization was traced to near-duplicates in the dataset (deduplication removed roughly a quarter of the data); distributed nearest-neighbor deduplication within multiple clusters (five clusters found 97% of duplicate pairs) eliminated training image reproduction in a 50k prompt test, and human evaluators slightly preferred the deduplicated model.

## Practical use

Provides concrete practices for training-data governance in image generation models: classifier-based filtering pipelines (specification, positive/negative sample collection, active learning, conservative recall-heavy thresholds), keyword-frequency proxy metrics for filtering bias, a reweighting formula, and cluster-based deduplication to cut computational cost—transferable to cleaning large image-text datasets.

## Evidence and limitations

Evidence rests mainly on GLIDE comparison experiments, keyword-frequency proxy metrics, and duplicate-pair discovery rates on small subsets—internal OpenAI-reported results at the time. The blog acknowledges high filter false positives (about 5% of data filtered), that bias and memorization remain unresolved, and that reweighting only addresses bias introduced by filtering, not pre-existing bias in the original data.

[Source](https://openai.com/index/dall-e-2-pre-training-mitigations)
