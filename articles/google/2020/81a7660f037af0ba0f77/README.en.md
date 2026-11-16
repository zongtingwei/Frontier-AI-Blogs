# How data center security works at Google

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2020.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2020-06-30

After an on-site visit, the author details Google's six layers of physical data center security: a strictly enforced “least privilege” protocol checked by badge readers at every access point; dual verification via badge plus circle lock with iris scanning to prevent tailgating; an isolated loading dock; and meticulous barcode- and asset-tag-based tracking of every hard drive from acquisition to destruction, with failed drives wiped to zeros in a multi-step process or physically destroyed if erasure fails. At the technology level, most server boards are custom-designed with the Titan security chip, and data is encrypted both in transit and at rest.

## Practical use

Learn concrete implementations of data center physical security, hard drive lifecycle management, and encryption—useful as a reference for cloud security architecture.

## Evidence and limitations

The content is Google's official account with a promotional nature; some security details are withheld, and it does not represent an industry-wide standard.

[Source](https://blog.google/innovation-and-ai/infrastructure-and-cloud/global-network/how-data-center-security-works)
