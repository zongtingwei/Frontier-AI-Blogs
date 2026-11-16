# Admin console updates for 2SV and SAML SSO controls

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2020.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2020-05-20

The blog introduced a new 2-Step Verification settings area, per-organizational-unit control of 2SV enrollment, and interface safeguards intended to reduce the risk of administrators enforcing 2SV before enrollment and locking themselves out. SAML application single sign-on settings were also moved to a dedicated security section; functionality was unchanged, but certificate management and IdP metadata download were streamlined, with availability for all G Suite and Cloud Identity customers at that time.

## Practical use

Administrators could deploy 2SV enrollment policies by organizational unit, use exception groups for special users, and manage SAML certificates and IdP metadata in the dedicated area.

## Evidence and limitations

The post stated that SAML functionality itself did not change; the initial per-OU 2SV state depended on the organization-wide setting before launch, and no measured security or lockout reduction results were provided.

[Source](https://workspaceupdates.googleblog.com/2020/05/new-admin-controls-2-step-verification-SSO-SAML.html)
