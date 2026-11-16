# Protecting Google Cloud Customers from New Vulnerabilities Without Impacting Performance

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-01-11

The blog gives more detail on Google’s mitigations for the three speculative-execution vulnerabilities. Google deployed solutions for Variants 1 and 3 in production infrastructure and used Retpoline to modify binaries at compile time against Variant 2 without source changes or disabling speculative execution; the official report said all GCP services had protections for known variants by that time, with no related support tickets or perceptible performance degradation observed.

## Practical use

It is a historical case study of compile-time security mitigation, Retpoline, layered cloud-infrastructure defense, and deployment without customer downtime.

## Evidence and limitations

The performance and coverage claims are Google’s internal measurements and reports for its own platforms. They cannot be directly generalized to other hardware, compilers, cloud providers, or workloads, and the post is not a current vulnerability status.

[Source](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/protecting-our-google-cloud-customers-new-vulnerabilities-without-impacting-performance)
