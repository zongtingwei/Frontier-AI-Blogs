# Expanding multi-party-approvals to domain-wide-delegation actions

Source: https://workspaceupdates.googleblog.com/2024/08/multi-party-approvals-for-domain-wide-delegation-actions.html

### What’s changing

Earlier this year, we announced [multi-party approvals for sensitive actions](https://workspaceupdates.googleblog.com/2024/04/multi-party-approvals-for-sensitive-admin-actions.html) taken in the admin console, specifically requiring one admin to approve actions taken by another. At launch, these protections applied to several settings, including 2-step verification, account recovery, and more.

Today, we’re expanding multi-party approvals to include [domain-wide-delegation](https://support.google.com/a/answer/162106). Domain-wide-delegation is a powerful feature which allows admins to grant third-party applications permission to access your Workspace users’ data. Bringing this feature under the umbrella of multi-party-approvals helps mitigate the risk of data exfiltration by internal bad actors or if admin credentials have been compromised.

Overall, multi-party-approvals help ensure no sensitive action happens in a silo and, most importantly, helps prevent unauthorized or accidental changes from being made. This added layer of approval helps ensure actions are being taken appropriately and not too broadly or too often. For more information, see our [original announcement](https://workspaceupdates.googleblog.com/2024/04/multi-party-approvals-for-sensitive-admin-actions.html).

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjZ-YjWB2weZCSYQ_2xe1priDhTP5kbo9m_vZZiWc9PLE32nTolavuTtQ-JpEvAsP5ODjxf_2Uf1oIjtlk8UhiWLOrKUB44oOPShPYWCLz0mg5xyBQKvI_wujq3v84wHnLDgv_LnB04rwG8kCTstO8pWPayK7QNXuKzG3e9YCzd7sSbNu_ev6NkgEJgHDE/s16000/9sMCnxLkdNVoNdV.png)

*When domain-wide-delegation changes are attempted, admins will be required to submit the change to a super admin for approval.*

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhP4eiB4-_HT8tK9Fk7hAI-7_J42hDdr4_zow4G0RFHEcZvNhomeHDgb1ybtULZkU2xATmeGYWlS9FAJs108TvnBRmn05mJATY21xJpT1bueyCsRU5_UHABFdfg29eSK780HrUbNgk8ML8JgjA32qNfUZEGTfETCqN2iVwOwCxXhgKw14K5s8EynCu9Hm8/s16000/kB5ARYsH9SBwFd4.png)

*Super admins can review and take action on these requests in the Admin console by navigating to Security > Multi-party approval. Super admins will also receive email alerts when a change is requested or any other protected action is attempted.*



### Getting started

- **Admins:** The multi-party approvals feature is available for eligible Workspace customers with two or more super admin accounts. Multi-party approvals are **OFF** by default and can be turned on in the Admin console by going to *Security > Multi-party approval settings*. Visit the Help Center to learn more about [multi-party approvals for sensitive actions](https://support.google.com/a/answer/13790448).

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Available now.

### Availability

- Available for all Google Workspace customers
