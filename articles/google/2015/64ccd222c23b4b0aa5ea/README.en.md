# New Domain Management APIs in the Admin SDK

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2015.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2015-10-05

The blog introduces domain management APIs in the Admin SDK, allowing enterprise developers and administrators to manage domains in a Google Apps account programmatically. The Customers API can swap the current primary domain with a selected secondary domain, while the Domains API can add or remove domains and add aliases for primary or secondary domains; aliases for secondary domains can only be added through the API. The article also says that users moved to a secondary domain are subject to specific restrictions and can later be renamed through the Users API.

## Practical use

Useful for automating enterprise domain migrations, rebranding, domain changes, and alias management.

## Evidence and limitations

Changing the primary domain imposes restrictions on users moved to the secondary domain, with details left to the Help Center. The source describes API capabilities and launch information but does not explain rollback, validation procedures, or broader compatibility conditions.

[Source](https://workspaceupdates.googleblog.com/2015/10/new-domain-management-features-in-admin.html)
