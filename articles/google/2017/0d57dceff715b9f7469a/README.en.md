# How App Engine Powered Super Mario Run

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-07-25

The blog describes how Nintendo and DeNA rebuilt the backend for the worldwide launch of Super Mario Run. In less than six months, the team adopted Google App Engine, used automatic scaling, and completed a Google Cloud Datastore test at three million accesses per second. The game launched in 150 countries, exceeded 40 million downloads in its first four days, and was reported to have launched without downtime.

## Practical use

The case offers a reference for combining managed services, capacity estimation, load testing, and automatic scaling when releasing a mobile application under extreme traffic expectations, with BigQuery planned for later log analysis.

## Evidence and limitations

The download count, test throughput, and successful launch are company-reported figures from the official case. They do not show that every application can achieve the same results; the experience was specific to Super Mario Run’s architecture and launch conditions.

[Source](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/how-app-engine-helped-power-super-mario-run)
