# Workspace multi-party approval adds per-setting controls, channel separation, and delegated reviewers

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-06-27

The blog described more granular multi-party approval controls for sensitive administrator actions: administrators could select individual settings requiring approval and configure separate approval rules for supported API and Admin console actions. Super administrators could delegate reviewers through a new role; reviewers had to hold both reviewer and requester privileges for the relevant action, ensuring they were authorized to perform it themselves and addressing unauthorized or accidental changes through permission design.

## Practical use

Useful for designing two-person approval workflows based on action risk and checking reviewers’ actual execution privileges, avoiding approval authority without the underlying permission to perform the action.

## Evidence and limitations

The feature was off by default, and eligible customers needed at least two super administrator accounts. Availability covered Enterprise Standard and Plus, Education Standard and Plus, and Cloud Identity Premium. Extended rollout began June 27, 2025, with completion expected by the end of July; the source provided neither verification of actual completion nor quantified security outcomes.

[Source](https://workspaceupdates.googleblog.com/2025/06/more-granular-controls-for-multi-party-approvals-for-sensitive-admin-actions.html)
