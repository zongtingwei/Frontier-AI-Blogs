# How British Charity Comic Relief Processed Millions of UK Pounds in Seven Hours on Red Nose Day

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-04-26

The blog describes how, during the 2017 Red Nose Day, Comic Relief ran its donation-processing systems on Pivotal Cloud Foundry hosted on Google Cloud Platform via technology partner Pivotal. The event anticipated peaks of up to 300 donations per second, nearly a million total donations, and 100,000 concurrent web sessions, ultimately raising over £73 million. The architecture used horizontally scalable, stateless microservices with three independent shards across datacenters in four countries on two continents, DNS-based traffic balancing, and an eventually consistent design so donations could continue despite multiple failures.

## Practical use

A concrete high-concurrency charity donation system case study; useful for its practices in multi-shard redundancy, eventual consistency, and multi-cloud deployment (the app ran on a private datacenter and three public clouds over five years without code changes), plus Pivotal Cloud Foundry deployment experience on GCP.

## Evidence and limitations

Figures and architecture come from an interview with Pivotal's engineering director and vendor self-reporting; the fundraising total is a post-event tally. Performance claims are experience sharing, not independent benchmarking.

[Source](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/how-british-charity-comic-relief-processed-millions-uk-pounds-seven-hours-red-nose-day)
