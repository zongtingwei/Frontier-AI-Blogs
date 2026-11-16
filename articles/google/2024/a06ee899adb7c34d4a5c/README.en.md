# Combine DLP Rules with Context-Aware Access to Restrict File Downloading, Printing, and Copying

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-07-31

Google Workspace administrators can combine Data Loss Prevention (DLP) rules with Context-Aware Access conditions to decide, based on context such as a user’s location or IP address, whether to enforce Information Rights Management on specific files. The controls can restrict downloading, copying, and printing, extending context-based access control from an entire application to the document level.

## Practical use

Organizations can apply finer-grained exfiltration protection to sensitive Drive files according to device or network context, such as allowing file actions only when access conditions are met.

## Evidence and limitations

The feature was off by default and required a DLP rule with an attached CAA access level; user actions depended on administrator configuration. The post reports a control mechanism rather than measured prevention results and limited availability to the listed Enterprise, Education, Frontline, and Essentials editions.

[Source](https://workspaceupdates.googleblog.com/2024/07/combine-data-loss-prevention-rules-with-context-aware-access-conditions-for-more-file-protections.html)
