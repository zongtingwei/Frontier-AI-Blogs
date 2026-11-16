# Improved attachment compliance in Gmail

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-01-24

The blog describes Gmail Data Loss Prevention (DLP), which lets G Suite admins scan and act on users' inbound and outbound email traffic. This launch improves attachment compliance: previously, custom file-type searches only checked the MIME header's filename extension, so renamed extensions could go unflagged; checking the 'Also match files based on file format' box now also scans attachment contents to determine file type. This applies only to custom file-type searches, as content scanning for types like Office documents, videos, and images already existed.

## Practical use

Helps admins configure stricter attachment compliance rules that detect attachments with renamed extensions, reducing data exfiltration risk; rule setup details are available in the Help Center.

## Evidence and limitations

Only covers several supported file types; rolled out to all G Suite editions in January 2018, affecting admins only; past capabilities do not reflect current service state.

[Source](https://workspaceupdates.googleblog.com/2018/01/improved-attachment-compliance-in-gmail.html)
