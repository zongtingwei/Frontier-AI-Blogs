# Approval workflow for enterprise users to request access to unconfigured apps

Source: https://workspaceupdates.googleblog.com/2025/08/app-access-control-request-access-approval.html

### What’s changing

We’re introducing a new approval workflow option for enterprise users to request access to third-party apps that have not been explicitly configured via App Access Control (AAC) by an admin. This only applies to apps which have not been configured. If a user is able to access an app today based on the policies configured by their admin, then there will be no change and they will continue to be able to access the app.

When end users attempt to access unconfigured third-party apps and get blocked, they will see an error screen with an option to raise a review request to admins. After the user submits a request, admins will be able to review the end user requests in app access control and make a decision.

This feature gives enterprise users a clear process for requesting access to apps they need, reducing the likelihood of them being completely blocked and improving their productivity. For admins, it provides a centralized and efficient way to manage and configure access for new applications within their organization, while maintaining control over data security.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjfh2uAv9L-d3fmZ_OVhBXLBBpD1qR8IYDCwoPNrOYxfNMArJb0bo_FBUbrewVjmCg79UaOFuP5GZF1ANZ_0rfbZoyoJ6q6ZJcc5SLNulBJykiNvZY2kF5avW5rMj_jn6K58-dJHtQ2-AK7fsA2DSsna7KDLIYhS7MXN1UPt9hGJzVyzXHqAusf4_WDSFY/w340-h400/app%20access%20blocked%20user%20dialog.png)

*An example of the dialog that the end user will see when access is blocked, with an opportunity to request access*

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjZ8D3vdr6Qx74Vw1vc1o0aDgKn4L44Am9QIC_5yUyzZ9oxp78N0cD2ScQEy4fKn0AzEbEhg2rhq_Ei383i1QkeuZEdePW-IVZU23vv_h8HDTRq8GsSTzV-FEXLapeedjZkESpqgizxLW-Acsn-MB9x1aSEb8MB9dm2FKoBSZ0zFTZnf9f4XafAms9WkA4/w640-h326/app%20access%20blocked%20request%20access.png)

*The dialog an end user will see if they choose to request access*

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiLJu-CGxHRRBmXxIOIeQ4vywhR3QG5d4jP6724N2jmqnz9aqfxeyzKAoQpjYuxY39oN8rnhO1o2tk4mQtSEF06cHKGXOKQkkU78vmThm09yO9B66X7yFZyhdS2jxbEYiAJKs0crp41v8_JY1Xlw1AGdECeljxI1aXPV-EB5E4fE270US7qfVYAiYbHnmU/s16000/app%20access%20requests%20admin%20review%20screen.png)

*The interface in the Admin console where admins can see and process access requests from users*

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgs6aLaaW8qy-f03z2sa_7c-_zT4yLQwUZ2S_5QDwjLHww4E7yIkE0ODmJeN3YO7j9PeZKCLnenn682vjuyDKqQNt59d5_pC3T_VUXeQoGV31-2COsBuEqiNFj4la4txeKauAo3mFsv-zSVlhnaawbTlz4LAhyphenhyphen9eoor5Yzly_BEbpma6iSOOwUIjtzktS0/s16000/app%20access%20requests%20admin%20config.png)

*The interface admins can use to configure access by OU*

### Who’s impacted

Admins and end users

### Getting started

- **Admins:** 
- This feature will be ON by default and can be enabled at the organizational unit (OU) level. You can enable the setting for users to request access to unconfigured apps in the Admin console under API Controls Settings. Visit the Help Center to learn more about [user requests for unconfigured apps](https://support.google.com/a/answer/16484119).
- **End users:** 
- There is no end user setting for this feature. When the approval workflow is enforced, users will see a new screen that allows them to request access to the app from their admin.

*![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhb7Mlena9nMMjobYtrgnyjWv9d5jQqWc_DzI458hKZF_ukqyAdv3BCJED6eqfwJ24rB3Wa1NcnbJRCyg2YRTbl42VQC9Xjn35pIJAzPL-Tn0SUJ19Wa-9WJi_wTmY3FtgIXXpK9PZIDNEUj3yndlKJemtL3LCQdCnTpA-bZazZUBx6gz0PJtA052mMAO8/s16000/App%20access%20requests%20admin%20settings.png)*

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on August 14, 2025.

### Availability

- Available to all Google Workspace customers

### Resources

- [Google Workspace Admin Help: Manage access to unconfigured third-party apps for users](https://support.google.com/a/answer/16484119) 
- [Google Workspace Admin Help: Control which apps access Google Workspace data](https://support.google.com/a/answer/7281227)
