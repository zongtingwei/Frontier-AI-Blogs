# Google Admin Console Changes Drive External Sharing Reports

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2016.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2016-02-03

Google removed the “Shared outside domain” metric from the Highlights report and the “Externally shared files” column from the Security report because the previous metrics did not include consumer accounts or Google Groups with external members. It also renamed several sharing categories and audit events to distinguish external link sharing, internal link sharing, and link-sharing access changes. The Drive audit report was available only to Google Apps Unlimited customers.

## Practical use

Administrators should update report interpretations and monitoring mappings so the removed metrics are not treated as complete external-sharing counts, and should use the revised names to distinguish public, domain-wide, and recipient-specific sharing.

## Evidence and limitations

The announcement describes the removal, renaming, and planned improvements at that time; it does not provide a replacement comprehensive metric or a historical-data migration method.

[Source](https://workspaceupdates.googleblog.com/2016/02/more-accurate-reporting-on-google-drive.html)
