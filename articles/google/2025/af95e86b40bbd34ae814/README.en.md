# Google Forms Adds Separate Controls for External Responses and Sharing

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-06-17

The blog introduced two independent Forms administrator settings governing whether domain users could answer external forms and whether forms owned within the domain could accept external responses. Both overrides were enabled by default and could be applied by organizational unit, exempting form responses from the corresponding Drive external-sharing restrictions; disabling them applied the relevant Drive policies, potentially restricting external responses or submissions. The announcement said this could help reduce data exfiltration risks, with a gradual rollout to all Workspace customers beginning on June 17, 2025.

## Practical use

Administrators can define separate policies for collecting external form responses and allowing employees to complete external forms, and check whether the default overrides meet organizational requirements.

## Evidence and limitations

Disabling an override does not necessarily prohibit all external responses; the outcome depends on the corresponding Drive policy. End users had no setting for this feature, and the post supplied no quantitative validation of reduced data exfiltration risk.

[Source](https://workspaceupdates.googleblog.com/2025/06/new-admin-settings-to-control-google-forms-responses.html)
