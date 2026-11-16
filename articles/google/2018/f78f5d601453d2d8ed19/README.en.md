# How Google Cloud Helps the Broad Institute Slash the Cost of Research

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-02-12

The blog describes how the Broad Institute reduced the per-genome cost of running its GATK Best Practices pipeline on GCP from $45 in 2015 to a little over $5, about a 90 percent reduction. Optimizations include sizing machines per task (roughly 30 percent savings), defaulting to Preemptible VMs priced 80 percent lower (an extra 35 percent), matching Persistent Disk storage to workloads (another 15 percent), and Verily-contributed HTSJDK code enabling direct streaming reads from Cloud Storage. Broad sequences a human genome every 10 minutes on average, has processed more than 76,000 genomes, generates 24TB of data per day, and stores over 36PB on GCP. The open-source GATK 4.0 pipeline is accessible free via FireCloud, with a $250 compute-and-storage credit for the first 1,000 applicants.

## Practical use

Lists concrete cloud cost-optimization techniques for genomics pipelines with their respective contribution percentages, a useful reference for bioinformatics pipeline migration and cost tuning.

## Evidence and limitations

Cost and data-volume figures are self-reported by Google and the Broad Institute; the $250 credit was a limited-time promotion at the time and carries no ongoing validity.

[Source](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/our-genes-how-google-cloud-helps-broad-institute-slash-cost-research)
