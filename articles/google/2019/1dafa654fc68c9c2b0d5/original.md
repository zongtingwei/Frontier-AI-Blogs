# Set group membership deletion limits in Google Cloud Directory Sync

Source: https://workspaceupdates.googleblog.com/2019/11/set-group-membership-deletion-limits-in-gcds.html

### Quick launch summary

You can now set group membership deletion limits in Google Cloud Directory Sync (GCDS). By adding these limits, you can prevent accidental removal of memberships from groups, as those errors can inadvertently cause users to lose access to things like Drive files and Google Cloud Platform resources.
Limits are not required and can be anywhere from 0-100% or any number greater than 0. Once a limit is set, if a sync attempts to delete more than that percentage or amount of members in any group, the sync will abort.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgpwYdr3Jqj_CjuOmy3uVsxCyzgbeXVKNzLMggVe9pAY7uZANhcXKNKLNRkDPiUqiZTfS5FS9SWwHPjLVAFlHqQhO8hFCX_QgkphREuehHMl8hgKCGbCi5Tb0_PjNo6vz3K0QGcSdgccvI/s640/Deletion+limits.png)

Please

[make sure you are using the most up-to-date version of GCDS](https://support.google.com/a/answer/6120989)to access this feature.

### Availability

**Rollout details**

- [Rapid Release domains:](https://support.google.com/a/answer/172177) This feature is fully available.
- [Scheduled Release domains:](https://support.google.com/a/answer/172177) This feature is fully available.

**G Suite editions**

- Available to all G Suite editions

**On/off by default?**

- This feature will be OFF by default and can be enabled at the GCDS group level.

**Stay up to date with G Suite launches**
