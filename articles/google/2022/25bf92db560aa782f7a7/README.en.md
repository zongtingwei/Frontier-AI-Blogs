# Send group membership information in outbound SAML responses

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-05-23

Administrators can now configure SSO to send group membership information as part of SAML responses when users sign in to applications through SAML SSO. Applications can use these attributes to assess authorization and implement other business logic, while the existing ability to send user attributes remains configurable.

## Practical use

This is useful for application authorization, access control, and workflow decisions based on group membership.

## Evidence and limitations

Administrators must configure group membership mapping and SAML SSO; there is no direct end-user impact. The blog says the feature began a gradual rollout on May 23, 2022.

[Source](https://workspaceupdates.googleblog.com/2022/05/group-membership-info-outbound-saml-responses.html)
