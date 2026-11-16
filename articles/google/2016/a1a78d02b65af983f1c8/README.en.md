# Google Drive Improves Deduplication for Uploaded Files

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2016.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2016-09-06

Google Drive changed how it handled files downloaded from Drive, modified locally, and uploaded again. When a file with the same filename as an existing file was uploaded, Drive deduplicated it and placed the old file in revision history; folders with the same name were merged as well. Users who wanted a separate copy could click “Keep as separate file” after upload. The blog said the feature was available on the web for Rapid release users at that time.

## Practical use

Useful for repeatedly uploading revised files, reducing duplicates while preserving a way to return to an earlier version.

## Evidence and limitations

Deduplication was described in terms of matching filenames, but the blog did not state all rules for same-name files with different contents. Availability and rollout reflect the status reported at that time.

[Source](https://workspaceupdates.googleblog.com/2016/09/improving-deduplication-flow-when.html)
