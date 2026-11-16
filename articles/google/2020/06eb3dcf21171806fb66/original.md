# Important changes to less secure apps and account recovery management in the Admin console

Source: https://workspaceupdates.googleblog.com/2020/03/lsa-account-recovery-settings-changes.html

### What’s changing

We’re making some updates to how you manage less secure app (LSA) settings and account recovery (AR) settings in the Admin console. This is part of a wider migration of our Admin console pages to a simplified and more streamlined experience, and will affect the sections at
*Admin console > Security > Settings > Less Secure Apps*and

*Admin console > Security > Settings > Account Recovery*. In those sections you may notice:

- An updated interface, which reorganizes the settings to make them easier to find and change.
- A new system to apply group-based policies in these areas. As a result of this change, existing settings will be migrated to the new system. See "Additional details" below for more information.

### Who’s impacted

Admins
### Why it’s important

The interface updates will make security settings more findable and scannable, reducing the number of clicks it takes to manage these settings. The new group-based policy system is the same one used in
[other areas of the Admin console](https://gsuiteupdates.googleblog.com/2019/07/use-groups-to-control-more-g-suite-settings-admin.html)and so should be more familiar and intuitive than the legacy system. The new system allows for multiple group based policies to be applied in a single UI view, and makes it possible to manage policies exclusively using groups, instead of a combination of OU-based policy with group-based exceptions.

### Additional details

As part of migrating LSA and AR pages to the new UI, we will migrate any currently applied group-based policies to the new groups-based system. This migration will have no functional impact for most customers.
However, for a very small number of organizations (specifically those that currently have group based policies for LSA and AR applied at child-OU levels,) this transition may impact your existing settings. We will email the

[primary admin](https://support.google.com/a/answer/7437937)at affected domains with more details on how we will do the transition, and instructions for how to prepare. If you don’t receive an email, no action is required.

### Getting started

**Admins:**Existing policies will be migrated to the new group-based policy system automatically unless you’re notified by email (see “Additional details” above). Visit the Help Center to learn more about

[using groups to manage Admin console settings](https://support.google.com/a/answer/9050643),

[controlling access to LSAs](https://support.google.com/a/answer/6260879), or

[setting up account recovery for users](https://support.google.com/a/answer/33382).

**End users:**There is no end-user impact unless admins change settings applied to them.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi42AjDuflyzzwdFHt1ov33w-Oqkw-JobA-QrRgpQLKa-n-KAPMy7rGy1Tj6HkyFAUUPN1GCu6tjMg5eE1-w5ro4uJuR_ZVZQyjP6M-ONwPAG1ng2h-ipBOqXpXliQ5-mhNSYT09NCc9fw/s640/LSA+Before.png)

*Before*

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhqRXT561exGjvW0uNCk0JVZ9Zbolumq2HZ08cCDJFYtNNmj4sKxb3GcpurnH5V7kf0epiMpQhD1Lk3xnSop-2DcP_arsMgLVTJ5XdRiEd_m7Ld_CCyNm3UP9dZ3yCyUJsk6YHNCR0PXc0/s640/security+settings+after.png)


*After*

### Rollout pace

- [Rapid and Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on March 11, 2020.

### Availability

- Available to all G Suite customers
