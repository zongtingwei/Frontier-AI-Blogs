---
article_id: 41d9ad8adf0b5fc6b5ec
source_content_hash: ada8205caf66de41676841e590f913fbfa7a5280d03014197cd2ec249e81234a
source_summary_hash: 9094882cd49e2bd68d34a98162820035ea93ea7f9b4944fb2347925f02617a79
generated_at: '2026-11-16T13:03:32+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: With Retpoline, we could protect our infrastructure at compile-time
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:03:32+00:00'
  input_hash: 9c2755909dcb195cdc757eec6c3d7b479540b3f9ba2544140a40eba270243f19
---

# Protecting Google Cloud Customers from New Vulnerabilities Without Impacting Performance

The blog gives more detail on Google’s mitigations for the three speculative-execution vulnerabilities. Google deployed solutions for Variants 1 and 3 in production infrastructure and used Retpoline to modify binaries at compile time against Variant 2 without source changes or disabling speculative execution; the official report said all GCP services had protections for known variants by that time, with no related support tickets or perceptible performance degradation observed.

## Practical use

It is a historical case study of compile-time security mitigation, Retpoline, layered cloud-infrastructure defense, and deployment without customer downtime.

## Evidence and limitations

The performance and coverage claims are Google’s internal measurements and reports for its own platforms. They cannot be directly generalized to other hardware, compilers, cloud providers, or workloads, and the post is not a current vulnerability status.

[Source](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/protecting-our-google-cloud-customers-new-vulnerabilities-without-impacting-performance)
