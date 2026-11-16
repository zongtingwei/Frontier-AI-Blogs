# Enhancing data regions by supporting more data types and products

Source: https://workspaceupdates.googleblog.com/2019/04/improving-data-regions-expanded-support.html

*This announcement was made at[Google Cloud Next ‘19](https://cloud.withgoogle.com/next/sf) in San Francisco. Check out [Next OnAir](https://cloud.withgoogle.com/next/sf/next-onair) to tune into the livestream or watch session recordings following the event.*

### What’s changing

G Suite’s globally distributed cloud infrastructure reduces latency and protects data with geo redundancy. Therefore, most organizations choose not to geo-restrict their data. However, some organizations have preferences around where their data is stored at rest. To serve this need, last July, we introduced
[data regions](https://gsuite.google.com/products/admin/data-regions/)allowing you to

[choose the regions where covered G Suite data at rest is stored](https://gsuiteupdates.googleblog.com/2018/07/gsuite-data-regions.html)- globally distributed, US or Europe. We’re now launching enhancements to data regions with two key updates:

- Coverage for Backups: Backup data for [covered Apps](https://support.google.com/a/answer/7664194) is now included.
- Coverage for additional products: Forms’ and new Sites’ covered data is now included.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjV34A7FhlRLZk3cwpvz_tqnzf0D8G1olgbrsKYDgpcL4wOCs8mDDBFlMmwUa-Y_r_HAiGnPvAGIebP7zCpDW-HNlu-ZafCKOHUBZzVd9I9Ofmu3fdFBOqZzaeddC2oxXlJQhDnPlR2GGo/s640/Gsuite_DataRegions+%25281%2529+%25281%2529.gif)

### Who’s impacted

Admins only
The expanded product and data coverage will not alter any previous settings you may have configured. Your existing settings will be applied to the additional apps and data types covered with this release. As with the prior release, there is no impact to your end users.

### Why you’d use it

Data regions has been built keeping in mind the requirements of a geographically dispersed organization. With data regions, you can create as many organizational unit-specific regions as you want with no minimum seat requirements. Your end users don’t have to deal with downtime and continue to enjoy full edit capabilities of all files, even during a data move. Additionally, when file ownership changes happen, or users switch OUs, covered data is moved dynamically according to your settings.
### How to get started

- **Admins:** See our Help Center to learn how to [choose a geographic location for your data](https://support.google.com/a/answer/7630496).
- **End users:** No action needed.

### Additional details

To ensure visibility into your data move progress, there will be a new ‘Backups’ tab in the data regions dashboard (
*Admin console > Dashboards*). The tab shows a breakdown of the Backup data move progress for each of the covered products. See image below for an example of the new dashboard view.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgQKZ3I0t14GaIFiO9YwEBg92rdwPXOhLOiF_kzSw1WXRs2Rs4qWaqLLY7EAcxiFYMpQ8InMwkgG322MhYqAj_tnzuLWq8hEfnsNr3wolwAc1VDBLpF-v2eY5r6922YhKT7JRvC7B0Sdb4/s640/data+regions+for+backups.png)

### **Helpful links**

- [Help Center: Choose a geographic location for your data](https://support.google.com/a/answer/7630496)
- [G Suite Updates blog (July 2018): Choose the regions where your data is stored](https://gsuiteupdates.googleblog.com/2018/07/gsuite-data-regions.html)
- [Google Cloud Blog: Increasing trust in Google Cloud: visibility, control and automation](https://cloud.google.com/blog/products/identity-security/increasing-trust-in-google-cloud-visibility-control-and-automation)

### Availability

**Rollout details**

- [Rapid Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on April 11, 2019
- [Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on April 11, 2019

**G Suite editions**

- Available to G Suite Business, G Suite Enterprise, G Suite Enterprise for Education and Drive Enterprise
- Not available to G Suite Basic, G Suite for Education, and G Suite for Nonprofits

**On/off by default?**

- For customers already using data regions, expanded product and data type coverage will automatically be supported according to the pre-established settings.
- For customers not using data regions, it will be OFF by default and can be enabled on the Company Profile page at individual OU levels.



**Stay up to date with G Suite launches**
