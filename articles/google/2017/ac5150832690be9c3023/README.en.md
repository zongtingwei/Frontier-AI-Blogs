# Building Tools with GCP to Help Developers Be More Efficient

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-12-08

The blog describes Rocro Inc, a subsidiary of Sony Network Communications, building three CI SaaS products on Google Cloud Platform: Inspecode (source code review), Docstand (API documentation), and Loadroid (load testing), started in spring 2015, validated internally, then released publicly. The team chose GCP mainly for App Engine's fully managed platform, eliminating the need for a dedicated infrastructure engineer, with Kubernetes Engine's Job feature running an isolated container per git push, per-job CPU limits, and Cloud Storage and Cloud Datastore.

## Practical use

Shows how a small team can run multi-tenant SaaS at low operational cost using fully managed services and job isolation, useful when planning CI-style service architectures.

## Evidence and limitations

A vendor self-reported case study with no quantified performance or cost data; product availability and stack details reflect the period of the blog.

[Source](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/building-tools-gcp-help-developers-be-more-efficient)
