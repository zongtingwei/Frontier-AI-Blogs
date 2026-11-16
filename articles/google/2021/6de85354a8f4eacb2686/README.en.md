# Google and WHO collaborate on an offline-capable Android FHIR SDK

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-12-08

The blog describes Google's collaboration with WHO on an open-source Android SDK using FHIR standards to address fragmented data formats and difficulties exchanging healthcare data. The SDK supports local storage and processing, offline operation, synchronization when connected, and data access and search components; Google stated that application data is strongly encrypted and that the SDK does not send or share data with Google. WHO was using it to develop EmCare, a decision-support application for emergency settings based on SMART Guidelines, while broader SDK release remained planned.

## Practical use

The work offers an architectural reference for healthcare applications in areas with unreliable connectivity, including offline-first operation, standardized data exchange, and guideline-based decision-support components.

## Evidence and limitations

The article describes an SDK under development and intended application directions, without measured deployment scale, development time savings, or clinical outcomes. Encryption and the absence of data sharing with Google are design and functionality statements in the article, not independent security audit findings.

[Source](https://blog.google/innovation-and-ai/technology/health/working-who-power-digital-health-apps)
