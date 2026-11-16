# Gmail data loss prevention now supports “sensitive content snippets”

Source: https://workspaceupdates.googleblog.com/2025/03/gmail-data-loss-prevention-sensitive-content-snippets.html

### What’s changing

We [recently launched](https://workspaceupdates.googleblog.com/2025/02/gmail-data-loss-prevention-general-availability.html) data loss prevention for Gmail and, beginning today, Admins can see “[Sensitive content snippets](https://support.google.com/a/answer/14149036)” for Gmail messages that trigger [data loss prevention rules](https://support.google.com/a/answer/9646351). This content is logged  in the [security investigation tool](https://support.google.com/a/answer/7575955) and admins can use the information to better identify security risks, determine whether a false positive was returned, and decide on an appropriate course of action.

Snippets are already available for DLP events for Drive, Chat, and Chrome. Visit our [Help Center](https://support.google.com/a/answer/14149036) and our [previous announcement](https://workspaceupdates.googleblog.com/2023/12/data-loss-prevention-rule-violation-snippets.html) for more information.

![](<https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiCxSY8xq5o7i1UNmCS3H5_8B0uQQ3l1JWfNAAU05mXJ6-bJrYjzpselG4GVbCqUdcYaflzc6BnzFFlZqMqEGJb2sWouqsmAuFo_6Iv3lLwwp_emAmDwrBRYtjWsK_V5LhqGVucF88FmscaNziSRK7gCie9Pi8b7WMm4ydmjc0R8C_NVP8fIGdXa3nz44Y/s16000/unnamed%20(31).png>)

*Matched content and information about the data detector type is displayed in the side panel under ‘Log Details’ in the Security Investigation Tool*

### Getting started

- **Admins:** 
- Make sure any admins who need to review the snippets have [the "view sensitive content" privilege](https://support.google.com/a/answer/9043255). Only super admins have the ability to [hide or unhide sensitive data from the log details](https://support.google.com/a/answer/14149036#Eight).
- Visit the Help Center to learn more about [preventing data leaks in email and attachments](https://support.google.com/a/answer/14767988), [viewing content snippets that trigger DLP rules](https://support.google.com/a/answer/14149036), [using Workspace DLP to prevent data loss](https://support.google.com/a/answer/9646351), and [the security investigation tool](https://support.google.com/a/answer/7575955).
- DLP Snippets can be configured  in the Admin console by going to *Security > Data Protection > Data Protection Settings > Sensitive Content Storage*. To view snippets in the security investigation tool, select any row from the “Description column” and scroll down to “Sensitive Content Snippets”. Here you’ll see the matched detector ID, the matched content starting character, and the matched content length.

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Full rollout (1–3 days for feature visibility) starting on March 18, 2025

### Availability

- **Frontline** Standard
- **Enterprise** Standard and Plus
- **Education** Fundamentals, Standard, Plus, and the Teaching and Learning add-on
- **Enterprise Essentials Plus**
- Also available for **Chrome Enterprise Premium**

### Resources

- [Google Workspace Admin Help: Prevent data leaks in email & attachments](https://support.google.com/a/answer/14767988)
- [Google Workspace Admin Help: View content that triggers DLP rules (beta)](https://support.google.com/a/answer/14149036)
- [Google Workspace Admin Help: Use Workspace DLP to prevent data loss](https://support.google.com/a/answer/9646351)
- [Google Workspace Admin Help: About the security investigation tool](https://support.google.com/a/answer/7575955)
- [Google Workspace Updates Blog: Workspace data loss protection (DLP) for Gmail is now generally available](https://workspaceupdates.googleblog.com/2025/02/gmail-data-loss-prevention-general-availability.html)
