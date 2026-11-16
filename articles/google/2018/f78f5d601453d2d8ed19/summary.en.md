---
article_id: f78f5d601453d2d8ed19
source_content_hash: 99b0f30bf2a3a2fa3e7c7eb016053bd039961a5e8b49ac4b12384b69595c08d6
source_summary_hash: 4e481c1011a927499d1b1c4d29a3ea0a48f6e4e4d8793d8c6a2ba833b87a218e
generated_at: '2026-11-16T12:53:49+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the cost of running Broad's GATK Best Practices pipeline has been reduced
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:53:52+00:00'
  input_hash: 1a9a1dbc90f57b439c6464f4ebfa403d89d8d02748bc2f6c3705cc8ca7d21f12
---

# How Google Cloud Helps the Broad Institute Slash the Cost of Research

The blog describes how the Broad Institute reduced the per-genome cost of running its GATK Best Practices pipeline on GCP from $45 in 2015 to a little over $5, about a 90 percent reduction. Optimizations include sizing machines per task (roughly 30 percent savings), defaulting to Preemptible VMs priced 80 percent lower (an extra 35 percent), matching Persistent Disk storage to workloads (another 15 percent), and Verily-contributed HTSJDK code enabling direct streaming reads from Cloud Storage. Broad sequences a human genome every 10 minutes on average, has processed more than 76,000 genomes, generates 24TB of data per day, and stores over 36PB on GCP. The open-source GATK 4.0 pipeline is accessible free via FireCloud, with a $250 compute-and-storage credit for the first 1,000 applicants.

## Practical use

Lists concrete cloud cost-optimization techniques for genomics pipelines with their respective contribution percentages, a useful reference for bioinformatics pipeline migration and cost tuning.

## Evidence and limitations

Cost and data-volume figures are self-reported by Google and the Broad Institute; the $250 credit was a limited-time promotion at the time and carries no ongoing validity.

[Source](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/our-genes-how-google-cloud-helps-broad-institute-slash-cost-research)
