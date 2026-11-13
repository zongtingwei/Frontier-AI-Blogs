---
article_id: 27d7361c784072cf5983
source_content_hash: 0103b46d402f8a602e95db96a77857ea24883a6d197af1d254848631339ada50
source_summary_hash: e12475bdb516762beceb78b0aeb1efb120a99a2038c4db5a6b5f00f41ccd95ab
generated_at: '2026-11-13T10:50:09+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Clio is an automated analysis tool that enables privacy-preserving
  analysis of real-world language model use.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:21+00:00'
  input_hash: 2af94f8b589ecd889b6507ed4b1cd9c5b70008d30e189208acc5388829fbff25
---

# Clio: A System for Privacy-Preserving Insights into Real-World AI Use

Clio uses Claude to extract conversation attributes, cluster them semantically, and build hierarchical summaries, analyzing real-world usage through abstraction and aggregation with minimum-cluster-size thresholds and privacy checks. In an analysis of one million conversations from Claude.ai free and Pro users, web and mobile app development exceeded 10%, learning and teaching exceeded 7%, and business strategy and operations approached 6%. The post also shows uses for detecting coordinated abuse and identifying false negatives and false positives in safety classifiers.

## Practical use

A methodological reference for post-deployment usage research and safety monitoring, especially for exploring population-level patterns beyond predefined risk categories and pinpointing where classifiers need improvement.

## Evidence and limitations

The sample reflects Claude.ai's specific user base and does not represent all AI use. Privacy protections can miss things, and authorized safety teams can review accounts further, so it is not fully untraceable; the article states Clio outputs were not then directly used to automate punishments.

[Source](https://www.anthropic.com/research/clio)
