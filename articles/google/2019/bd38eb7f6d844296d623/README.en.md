# Gmail making email more secure with MTA-STS standard

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-04-10

Blog describes Gmail starting to enforce the SMTP MTA Strict Transport Security (MTA-STS, RFC 8461) standard in beta, which requires authentication checks and good encryption for email in transit to deter pervasive monitoring and man-in-the-middle attacks. G Suite admins could set MTA-STS policies and reporting for incoming mail in their DNS server, and the security center (Enterprise editions only) would include MTA-STS recommendations. Enforcing Gmail would bounce back intercepted mail, and misconfigured policies at receiving servers could also cause bouncebacks.

## Practical use

Guides admins on the standard's purpose, potential bounceback causes, and configuration steps, and suggests asking partner organizations to deploy MTA-STS policies too.

## Evidence and limitations

Domain-level MTA-STS policies were off by default and needed enabling; security center suggestions were limited to G Suite Enterprise and Enterprise for Education; enforcement was in beta at that time.

[Source](https://workspaceupdates.googleblog.com/2019/04/gmail-making-email-more-secure-with-mta-sts.html)
