# A Recipe for Breaking the Record for the Most-Calculated Digits of Pi

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-03-14

The blog describes Emma Haruka Iwao using 25 Google Compute Engine virtual machines and y-cruncher to calculate 31,415,926,535,897 digits of pi. The calculation required about 170 terabytes of data and took about 121 days. Google Cloud published the result as disk snapshots so others could copy the data and continue working with it; the article presents the process in four steps covering inspiration, setup, execution, and sharing.

## Practical use

Useful for understanding how cloud virtual machines, storage, and long-running computation can be combined for high-performance computing, and for using the published snapshots in follow-up processing.

## Evidence and limitations

The record, duration, and resource figures come from the blog and the team’s report; no independent audit or detailed error analysis is provided. The calculation demonstrates pi computation and cloud infrastructure and cannot be generalized to performance on other scientific workloads.

[Source](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/most-calculated-digits-pi)
