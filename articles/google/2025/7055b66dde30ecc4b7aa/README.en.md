# Google Vault adds multi-party approval for exports

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-12-10

The blog introduced multi-party approval for creating exports in Google Vault: when enabled, an export initiated through the Vault interface requires approval by another authorized administrator in the Admin console before execution. Approvers can be super administrators or administrators with the delegated role and receive email notifications; requests expire after three days without approval, and Vault approval can be enabled independently of other settings.

## Practical use

Useful for establishing a two-person review process for sensitive data exports and assigning approval responsibilities through role delegation.

## Evidence and limitations

The feature is off by default and requires an eligible license and at least two super administrator accounts. Eligible editions are Enterprise Standard/Plus, Enterprise Essentials Plus, and Education Standard/Plus. API-triggered exports do not require multi-party approval. The explicit addition is approval for creating exports; the security description does not establish protection for all searches or deletions.

[Source](https://workspaceupdates.googleblog.com/2025/12/protect-vault-actions-multi-party-approvals.html)
