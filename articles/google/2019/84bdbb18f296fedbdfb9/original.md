# New ways to manage language settings using the Gmail API

Source: https://workspaceupdates.googleblog.com/2019/05/new-ways-to-manage-language-settings-gmail.html

### What’s changing

We’re extending the
[Gmail API](https://developers.google.com/gmail/api/)by bringing developers

[new ways](https://developers.google.com/gmail/api/guides/language_settings)to manage the language settings your users. If you currently have applications that configure Gmail accounts during migrations or initial on-boarding, this is a great way to ensure each account has the correct display language.

### Who’s impacted

Admins and developers.
### Why you’d use it

With these new language settings methods, it’s possible for apps to get and update a user’s
[Gmail display language](https://support.google.com/mail/answer/17091)all within one place—the Gmail API. You may have previously used the update language settings method in the

[Admin SDK’s Email Settings API](https://developers.google.com/admin-sdk/email-settings/#manage_language_settings)to handle these types of changes, but that

[will soon no longer be available](https://gsuiteupdates.googleblog.com/2018/10/email-settings-api-shutdown.html). These new methods are good replacements.

### How to get started

- **Admins and developers:** To try out the new methods, check out [the documentation](https://developers.google.com/gmail/api/guides/language_settings). If you have any issues, you can also use the [gmail-api](http://stackoverflow.com/questions/tagged/gmail-api) tag on StackOverflow.
- **End users:** No action needed.

### Additional details

With this update, we’re also bringing you additional functionality, like the ability to:
- Use these methods to manage the language settings of any user.
- Get the current display language of a user. This is great for tailoring your application to the user’s language.

Note: If you need pointers on how to migrate from using the Email Settings API, specifically the update language settings method, here’s a

[detailed migration guide](https://developers.google.com/gmail/api/guides/migrate-from-email-settings#managing_language_settings)to help you transition.

### Helpful links

- [Google Developers: The Gmail API: modern, fast, RESTful](https://developers.google.com/gmail/api/)
- [Google Developers: Managing Language Settings](https://developers.google.com/gmail/api/guides/language_settings)
- [Help Center: Change your Gmail language settings](https://support.google.com/mail/answer/17091)

### Availability

**Rollout details**

- [Rapid Release domains](https://support.google.com/a/answer/172177): These features are already available for all domains.
- [Scheduled Release domains:](https://support.google.com/a/answer/172177) These features are already available for all domains.

**G Suite editions**

- Available to all G Suite editions.

**On/off by default?**

- This feature will be OFF by default and can be enabled at the user level.

**Stay up to date with G Suite launches**
