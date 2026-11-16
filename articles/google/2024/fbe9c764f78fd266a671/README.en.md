# Protecting sensitive admin actions with multi-party approvals

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-04-09

Google introduced multi-party approvals, requiring one administrator to approve sensitive setting changes initiated by another administrator. Protected settings include 2-Step Verification, account recovery, Advanced Protection, Google session control, Login Challenges, and Passwordless in beta; approvers can inspect the affected scope and before-and-after configuration, and approved actions execute automatically.

## Practical use

Organizations with multiple super administrators can add review to high-risk identity and login changes, reducing the likelihood of unauthorized or accidental modifications.

## Evidence and limitations

The feature is off by default and is limited to eligible Workspace editions with at least two super administrator accounts. The announcement said extended rollout began April 9, 2024 and could take longer than 15 days.

[Source](https://workspaceupdates.googleblog.com/2024/04/multi-party-approvals-for-sensitive-admin-actions.html)
