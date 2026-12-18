---
article_id: cf1134280999fed071d2
source_content_hash: b0bcf6ae81760c57edf86a1c7225063910239b05e2158f02f86e95775c0fd08e
source_summary_hash: 323d9bc5ace83ed051ae0a9e313445043045cd2882950b7ea19d84be6dfe13a9
generated_at: '2026-12-18T01:59:11+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we remove and reweight some of these images to change what the model
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:39+00:00'
  input_hash: e398866f982ec9b58f72254104072ce0a5a911ffed17df83fa3419dac82bb403
---

# DALL·E 2 pre-training mitigations

OpenAI describes three pre-training mitigations for DALL·E 2. First, a self-trained classifier using active learning filtered graphic violence and sexual content images before training. Second, because filtering amplified bias (keyword frequency for 'woman' dropped 14% versus 6% for 'man'), samples were reweighted by P(unfiltered|image)/P(filtered|image) using a CLIP linear-probe classifier, reducing the frequency shifts to 1% and -1%. Third, image memorization was traced to near-duplicates in the dataset (deduplication removed roughly a quarter of the data); distributed nearest-neighbor deduplication within multiple clusters (five clusters found 97% of duplicate pairs) eliminated training image reproduction in a 50k prompt test, and human evaluators slightly preferred the deduplicated model.

## Practical use

Provides concrete practices for training-data governance in image generation models: classifier-based filtering pipelines (specification, positive/negative sample collection, active learning, conservative recall-heavy thresholds), keyword-frequency proxy metrics for filtering bias, a reweighting formula, and cluster-based deduplication to cut computational cost—transferable to cleaning large image-text datasets.

## Evidence and limitations

Evidence rests mainly on GLIDE comparison experiments, keyword-frequency proxy metrics, and duplicate-pair discovery rates on small subsets—internal OpenAI-reported results at the time. The blog acknowledges high filter false positives (about 5% of data filtered), that bias and memorization remain unresolved, and that reweighting only addresses bias introduced by filtering, not pre-existing bias in the original data.

[Source](https://openai.com/index/dall-e-2-pre-training-mitigations)
