# Configure Calendar interoperability with Microsoft Office 365 using the Microsoft Graph API

Source: https://workspaceupdates.googleblog.com/2025/05/calendar-interoperability-microsoft-office-365-with-microsoft-graph-api.html

### What’s changing

Beginning today, Admins can use the Microsoft Graph API to enable Calendar interoperability with Microsoft Office 365. The Graph API will replace the existing Exchange Web Services (EWS) API, which will [no longer be supported by Microsoft beginning October 1, 2026](https://techcommunity.microsoft.com/t5/exchange-team-blog/retirement-of-exchange-web-services-in-exchange-online/ba-p/3924440) – we recommend that admins update their interop configuration to Graph API as soon as possible.

Admins can configure interoperability via the Graph API in the Admin console by going to *Apps > Google Workspace > Calendar > Calendar Interop Management > Exchange availability in Calendar > Allow Google Calendar to display Exchange user availability*. The user interface has also been streamlined and admins can easily select an endpoint from a drop down list, and enter other details like the specific Microsoft domain that should be connected to Calendar, and specify role accounts for user availability and resource booking.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhkBawdplgztln-2dq8WhK0PforBWW_Qc9GYOrRWcP5iQssTm_XDvv29XVexo2hvcuru-o1ywY1OuIFA0NUMScS5ahNquYHvLNmPe0biAAKVKd4JlauR8dyKBct_hEUUUIdP_bB1LgML1kiwKff06TFG2yIUTaZAJbovhMGoKM47HoW-PFRj60GfSsswbs/s16000/cga1.png)

*Quickly select your endpoint type from the new drop down list*

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjDooiIk8IUUiYZ3hzq8PwEbXjh-GmnqNzcgwxePgnQHc4Ywj3Im5C1hQqyL-aILiJOklnu7fyRNPBpwU2imGXOnwrStdpscHxzIHs7l-Co-Tx7lRI7SC8tWrvwpaySOdVymT5MY1rxbTJzcQPX19Uk6G_bS9xNmgcvg9N3xHBj7jEP-dVAs0mfAtvPOxE/s16000/cga2.png)

*Enter additional details, like the Microsoft domain you want to connect to and role accounts.*

We’ve also made additional updates to improve the overall admin experience, including additional user interface updates and troubleshooting — keep reading for more information.

### Who’s impacted

Admins

### Why it’s important

These updates will ensure calendar interoperability continues after support for EWS ends and improve the overall experience for configuring and managing interoperability for admins. Additionally, the Graph API allows admins to grant access to Exchange calendar data only, ensuring access isn’t too broadly scoped.

### Additional details

- Also included in this update are the following improvements:
- Admins can use the same role accounts for user availability and resource booking when configuring their Graph API interop setup.
- We’re making it easier for admins to troubleshoot errors encountered while setting up interoperability. Admins can now see detailed information each step of the way which will help them work through potential issues in the setup configuration.
- The overall Admin user interface has been streamlined as well. Admins can define which domains are supported by which endpoint, and this information is neatly listed in a table. This makes it easily scannable and actionable, and helps avoid unnecessary queries trying to get the availability of users who are not part of a domain covered by the interop setup.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj6cC9OafwVx_kGonmVzjGHL1yzxOSWcrReIXKbLtWHucUd2viqk17QEB-k9SSD4W_2zWpNirzPwN0ZS1ozDGI3G06lUvzqDiXnpsE2JDIDXFPuF1RdjAfvNg4rvdprogr1IF_AqelzCDphMA3WUaFTRVtRc7yt0yvuSevH9JyvqZMEUytIIUYRA31mRi4/s16000/cga3.png)

*Apps > Google Workspace > Settings for Calendar > Calendar Interop management*

- If admins select EWS, or have existing endpoints set up using EWS, they will see a reminder banner that EWS will [no longer be supported by Microsoft](https://techcommunity.microsoft.com/blog/exchange/retirement-of-exchange-web-services-in-exchange-online/3924440) and to use the Graph API instead.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhMlaPCUA6xSbZ6yVhlwt2wMFHa4oyS15PZr0R8tguE8Mo1Qiiw0gUuSYBeiRNXknqJRvOUudhgGHvYZDySXfJraiBIbOKwILWjFFlVMZf6ZyON7BhyjXKDX9QiYgzbdU0wOVO6pKNWOUd3FoWCMydIiYPZTZ9LGlRxn1V_dzHoP-xtAzcP_CNo2SQdBgI/s16000/cga4.png)

### Getting started

- **Admins:** As the Exchange Web Services endpoint type will no longer be supported beginning October 1, 2026, we recommend updating your interop configuration to Graph API as soon as possible. Visit the Help Center to learn more about [Calendar interoperability](https://support.google.com/a/answer/7444958), and specifically [allowing Calendar users to see Exchange availability](https://support.google.com/a/answer/7437483).
- **End users:** There is no end user action required.

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on May 28, 2025

### Availability

Available for Google Workspace:

- **Business** Starter, Standard, and Plus
- **Enterprise** Starter, Standard, and Plus
- **Education** Fundamentals, Standard, and Plus
- **Frontline** Standard and Plus
- **Nonprofits**
