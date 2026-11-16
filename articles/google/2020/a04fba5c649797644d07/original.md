# Update Calendar Interop authentication with OAuth 2.0 to continue Microsoft 365 interop

Source: https://workspaceupdates.googleblog.com/2020/06/google-calendar-interop-oauth-exchange-online.html

### Quick launch summary

We’re enabling OAuth 2.0 authentication support for Google Calendar Interop with

[Microsoft Exchange Online (Microsoft 365)](https://docs.microsoft.com/en-us/exchange/exchange-online).

[Calendar Interop](https://support.google.com/a/answer/7444958)is a feature that lets you sync events and availability between Google Calendar and Exchange Online.

Currently, interoperability is available via Basic Authentication. Microsoft

[plans to stop supporting the use of Basic Authentication](https://techcommunity.microsoft.com/t5/exchange-team-blog/upcoming-changes-to-exchange-web-services-ews-api-for-office-365/ba-p/608055)to access Exchange Online on October 13, 2020. This only impacts Microsoft Exchange Online (Microsoft 365), not on-premise Exchange implementations. If you use Exchange Online, you should update your authentication to use

[OAuth 2.0](https://developers.google.com/identity/protocols/oauth2)by October 13 to ensure interoperability is not disrupted.

### Getting started

- **Admins:** If you're currently using Basic Authentication, you must set up OAuth 2.0. You will not be transitioned automatically. You can set it up at *Admin console > Apps > G Suite > Settings for Calendar > Calendar Interop Management*. Use our Help Center to [learn more about how to set up Calendar interop](https://support.google.com/a/answer/7437483).
- **End users:** No change in end user functionality.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjtTJHSQ-4Rji8RLIfzOSSb3IEsMM4ZBsVwXXnFNIP2pBobIqP6LIURP9LQZ6-pVYiSukFk62vETibkmCIoEQHC0CgMFqGUQJD3ryv449PUpVMoFlaOP8F7s_OvQTXo_tS3Yem7MqyNMfY/s640/oauth+for+cal+interop+hr.png)

*Calendar OAuth 2.0 setup in the Admin console*


### Rollout pace

- [Rapid and Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on June 23, 2020.

### Availability

- Available to all G Suite customers
