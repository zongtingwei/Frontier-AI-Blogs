# Gemini API Expands File Input Limits and Adds Cloud Storage and External URL Support

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-01-12

The blog introduced public HTTPS URLs, signed URLs, and GCS object registration as new Gemini API input methods at the time, allowing files to be read from existing storage with less backend downloading, forwarding, and repeated uploading. Registered GCS files could be reused across requests, with registration requiring an OAuth identity that had read access to the storage bucket. The maximum inline payload increased from 20MB to 100MB, measured after base64 encoding, with specific limits varying by data type.

## Practical use

It provides a basis for selecting file ingestion methods for multimodal applications: URLs or GCS registration for existing cloud storage, and inline data for smaller immediate inputs, reducing intermediate storage and transfer steps.

## Evidence and limitations

The 100MB limit is not a uniform raw-file-size allowance for every data type. GCS registration requires appropriate authentication and read permissions. The article mentioned the existing Files API's 48-hour file retention but did not claim that this retention rule had been universally removed, and it provided no measured throughput or latency results.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-new-file-limits)
