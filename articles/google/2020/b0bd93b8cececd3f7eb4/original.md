# Introducing two BeyondCorp Alliance partner integrations for improved context-aware access

Source: https://workspaceupdates.googleblog.com/2020/11/beyondcorp-alliance-checkpoint-lookout-devices-api.html

### What’s changing

We’re announcing new integrations with our [BeyondCorp Alliance](https://cloud.google.com/blog/products/identity-security/google-cloud-announces-new-partners-in-its-beyondcorp-alliance) partners Check Point and Lookout. The integrations, initially available in beta, are built using the [Devices API](https://gsuiteupdates.googleblog.com/2020/09/new-device-management-api-generally-available.html) and enable customers to use third party signals in context-aware access decisions.

### Who’s impacted

Admins

### Why it’s important

In the [BeyondCorp](https://cloud.google.com/beyondcorp) security model, device inventory, state, and security posture are central to making context-aware access decisions. So far our context-aware access solution obtained these signals from first party (i.e. Google) sources, such as Endpoint Verification. However our vision has always been to help customers to fully leverage their existing investments in security tools and controls, add key functionality and signals to Google’s context-aware access to achieve superior access control security posture for our customers. [The BeyondCorp Alliance](https://cloud.google.com/blog/products/identity-security/google-cloud-announces-new-partners-in-its-beyondcorp-alliance) is a group of partners that share our Zero Trust vision and who are committed to working with us to help our joint customers make it a reality.

Today, we are excited to announce the first integrations (in beta) with our BeyondCorp Alliance partners Check Point and Lookout, to use third party signals in our context-aware access decisions. For example, the mobile threat defence system might detect malware on the device and notify Google about a reduced security assurance, and customer-defined access rules can reduce the level of access allowed from such devices, without impacting access for that user from other devices or for other users. The integrations are built using the [new Devices API](https://gsuiteupdates.googleblog.com/2020/09/new-device-management-api-generally-available.html) we announced earlier this year. The API was designed to be used by partners in the BeyondCorp Alliance to add device security metadata, and also by customers to manage their device fleet.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjVpwsMlc5h1KRNWIhmeitCz-rfXmFypLV2OpSuR5SRbCFXqYjFgSnfwpkvWgXdBtdooMaxBDuP5VVOg9L9pjh35WEoOHe0D35wtys8tap2HRRnaTzMbeTsLNB9qJvYbuLqacX4-7mlTL4/w640-h346/BeyondCorp+Allice+Overview.png)

### Getting started

- **Admins**: Google customers who use Checkpoint or Lookout as their mobile threat defense solutions can benefit from the integration. Visit our Help Center for more information and to learn more about how to [set up third-party partner integrations](http://support.google.com/a?p=gem_3p_services).
You can also see blog posts by our partners to see more about how you can use [Check Point](https://blog.checkpoint.com/2020/10/12/how-sandblast-mobiles-integration-with-google-cloud-enhances-your-mobile-security-posture/) or [Lookout](https://www.lookout.com/documents/datasheets/us/lookout-google-cloud-integration-ds-us.pdf?utm_source=BL&utm_medium=BL&utm_campaign=WW-MU-MU-MU-MU-P_GG-Google_BeyondCorp_blog) solutions as part of this integration.
- **End users**: No impact for end users.

### Rollout pace

- [Rapid and Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on November 2, 2020

### Availability

- Available to Enterprise Plus, Enterprise for Education, and Cloud Identity Premium customers
- Not available to Essentials, Business Starter, Business Standard, Business Plus, Enterprise Essentials, and Enterprise Standard, as well as G Suite Basic, Business, Education, and Nonprofits customers
