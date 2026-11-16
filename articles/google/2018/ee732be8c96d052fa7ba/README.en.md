# Google Answers Questions About Meltdown and Spectre

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-01-05

The blog explained three attack variants caused by speculative execution: Variant 1 (CVE-2017-5753), bounds-check bypass; Variant 2 (CVE-2017-5715), branch-target injection; and Variant 3 (CVE-2017-5754), rogue data-cache load. Each requires separate protection. The official report said G Suite and GCP had been updated against known attack vectors and that Google Cloud could update its infrastructure through live migration; customers using their own operating systems still needed to apply security patches. It also reported negligible impact on most Google workloads while recommending testing in the actual environment.

## Practical use

The post helps explain the differences among the variants, the responsibility boundary between a cloud provider and customer operating systems, and basic approaches to patch deployment and performance evaluation.

## Evidence and limitations

Security status, patch availability, and performance impact were described as of the blog’s publication. The statement about negligible impact on most workloads was Google’s report; actual results depend on specific software, hardware, and workloads.

[Source](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/answering-your-questions-about-meltdown-and-spectre)
