# Setting Group Membership Deletion Limits in Google Cloud Directory Sync

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-11-04

The blog describes a new GCDS feature to set group membership deletion limits, preventing accidental membership removal that could make users lose access to Drive files or Google Cloud Platform resources. Limits are optional and can be 0-100% or any number greater than 0; if a sync attempts to delete more than the set percentage or amount in any group, the sync aborts. The feature is fully available, OFF by default, settable at the GCDS group level, and requires the latest GCDS version.

## Practical use

Helps GCDS admins add a safeguard against large accidental membership deletions during directory sync.

## Evidence and limitations

OFF by default and not required; reflects the feature at the time and requires upgrading to the latest GCDS version.

[Source](https://workspaceupdates.googleblog.com/2019/11/set-group-membership-deletion-limits-in-gcds.html)
