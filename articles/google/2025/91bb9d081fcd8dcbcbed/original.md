# Google Meet provides additional privacy for livestreaming with new eCDN On-Premises API 

Source: https://workspaceupdates.googleblog.com/2025/01/google-meet-ecdn-on-premises-api.html

### What’s changing

Earlier this year, we introduced [Enterprise Content Delivery Network (eCDN)](https://workspaceupdates.googleblog.com/2024/06/reduce-live-stream-bandwidth-consumption-with-ecdn-for-google-meet.html) to enhance livestreaming in  Google Meet. When configured by admins, eCDN has the potential to reduce bandwidth consumption to a fraction of the traffic volume through peer-assisted media delivery.

However, environments that have additional security requirements would not be able to benefit from the network traffic savings enabled by eCDN. That changes today with the introduction of the eCDN On-Premises API for Google Meet, which admins can use to configure their network for eCDN while keeping classified IP addresses and network information private. Specifically, IP addresses will be replaced with [self-assigned peering group names](https://support.google.com/a/answer/14763452?hl=en&ref_topic=14706906&sjid=4667140393738233151-EU) and encrypted information for session description protocol (SDP) handshakes. This ensures that no IP information is shared with Google, so customers can take advantage of eCDN while adhering to their own security guidelines.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjMWYB4acFbl5s4_RoBOSSdUjIUODk_qzjoiVxUQlAoKt3QjwAvsmc2Tl2RurkhHOoiAHzJ4ux8h-wksPrM_Vrwz4UC2B49iYCgTJGdoNgzD_VJ_ldsh1JRYBLqqXsegbgcsFDzzmpJ9-tc2VzOvzOjEXUr-y88qgqCncUZ5Hebo9YR2TFNSNKCOZc56JM/s16000/meet_ecdn_api.png)

*Admin console > Apps > Google Workspace > Google Meet > Meet video settings > eCDN*

### Who’s impacted

Admins

### Why it’s important

The eCDN On-Premises API can be used to deploy eCDN for Google Meet live streaming in a way that allows the eCDN tracker service to optimize peering topologies without access to internal network information such as IP addresses or subnets. A customer-supplied service uses the API to replace all IP address information with arbitrary text labels. The service also manages encryption of SDP offers/answers using encryption keys that are never made available to Google. Any decryption needed by client peers is performed completely inside the customer's own network. No network information is sent outside the organization's network, not even to Google. This ensures that bandwidth-optimized media delivery via eCDN can also be implemented in sensitive environments without compromising organizations’ internal security guidelines.

### Getting started

- **Admins:** Visit the Help Center to learn more about [configuring your network grouping using the API](https://support.google.com/a/answer/14762021), as well as our [developer documentation](https://developers.google.com/meet/live-streaming/ecdn-on-premises-api).
- **End users:** There is no end user action required.

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Extended rollout (potentially longer than 15 days for feature visibility) starting on January 9, 2025

### Availability

- Available for all Google Workspace customers

### Resources

- [Google Workspace Admin Help: Host large live streams with less bandwidth using eCDN](https://support.google.com/a/answer/14762021)
- [Developer Documentation: Work with the Meet eCDN On-Premises API](https://developers.google.com/meet/live-streaming/ecdn-on-premises-api)
