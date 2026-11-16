# Block apps from accessing G Suite data with app access control

Source: https://workspaceupdates.googleblog.com/2020/07/block-apps-access-control-google-data.html

### What’s changing

Last year, we [launched app access control](https://gsuiteupdates.googleblog.com/2019/11/manage-app-access-gsuite-data.html) to help all G Suite and Cloud Identity customers control access to G Suite data via OAuth 2.0 by third-party and domain-owned apps. Now, we're improving it by allowing admins to block apps from accessing any [OAuth 2.0 scopes](https://developers.google.com/identity/protocols/oauth2/scopes). This makes it easy for customers to quickly restrict apps that are deemed to be high-risk or compromised.

If an app is blocked, it will not be able to access any data from Google services. It will be blocked whether the app is on iOS, Android, or the web. If users try to authorize the app, they’ll see an authorization error message. Admins can [customize this error message](https://support.google.com/a/answer/7281227?#blockedmessage) if they choose.

### Who’s impacted

Admins

### Why you’d use it

G Suite has a robust developer ecosystem, with thousands of apps available via the G Suite Marketplace and directly to customers, and a rich API framework enabling customers to develop custom apps. Not all apps, however, conform to every enterprise customer’s security policy, so our customers and partners value controls to manage third-party apps accessing G Suite data.

Previously, admins could trust or limit access by specific apps. Now, we’re streamlining this to make it easier to manage potentially thousands of apps, and to help you to more quickly block apps when needed. By adding an option to block an app, you can quickly and efficiently protect data when an app is compromised or high-risk. 

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjT6VBOKcaHw2HO3frbYAUGqYkv5jyLlMo9vXMCJa0LdCiqw4_k6_WxIQ_5CK0ur3xas_u5-Zmb-2U_leN8jxkTBNBtzIe3EGnyXueRC-AQdEu9h9Qx9_T171sMEtz7SebEmDxkMd5BqGI/w625-h323/block+apps+admin+console.png)


*You can now block app access to OAuth 2.0 scopes via the Admin console.*


![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEg3tHlHlRuf_SttmV_wFhpkHwqlBczSlYVHzKWz-Kw40_H9PVjET_dLEVJWqqET852TXeM1U6YlLpABDTITPAPoSxWJ5vCr2iCniriwKHQplERVeIKXQIWCDNQXYtW7P4lhDS8UVL2KgjM/w625-h323/trusted%252C+limited%252C+and+blocked+apps.png)

*Apps can now be trusted, limited, or blocked.*


### Getting started

- **Admins:** Go to *Admin console > Security > API controls > App access control* to start using the feature. Visit the Help Center to learn more about how to [control which third-party & internal apps access G Suite data](https://support.google.com/a/answer/7281227).
- **End users:** There is no end user setting for this feature.

### Rollout pace

- [Rapid and Scheduled Release domains](https://support.google.com/a/answer/172177): Full rollout (1–3 days for feature visibility) starting on July 21, 2020

### Availability

- Available to G Suite Basic, G Suite Business, G Suite Enterprise, G Suite for Education, G Suite Enterprise for Education, and G Suite for Nonprofits customers
- Not available to G Suite Essentials and G Suite Enterprise Essentials customers
