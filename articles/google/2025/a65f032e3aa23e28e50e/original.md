# Data classifications labels for Gmail are now generally available

Source: https://workspaceupdates.googleblog.com/2025/04/data-classification-labels-for-gmail-generally-available.html

### What’s changing

In 2024 we introduced data classification labels for email in [open beta](https://workspaceupdates.googleblog.com/2024/11/open-beta-data-classification-labels-gmail.html), and since then we’ve introduced several feature enhancements including:

- Auto-classification labeling with [data loss prevention (DLP) rules](https://support.google.com/a/answer/14767988?sjid=10103587203252669323-NC).
- [Instant application of DLP rules](https://workspaceupdates.googleblog.com/2025/03/gmail-data-loss-prevention-rules-classification-labels-now-applied-instantly-.html) and actions triggered by classification labels on the web.
- “[Sensitive content snippets](https://support.google.com/a/answer/14149036)” for Gmail messages that [trigger data loss prevention rules](https://support.google.com/a/answer/9646351).
- Events related to labeling, like “label\_applied” or “label\_removed” are now included in audit logs, allowing admins to generate reports based on label values for further analysis.
- Support on [Android and iOS devices](https://workspaceupdates.googleblog.com/2025/02/gmail-data-classification-labels-android-ios.html).

Beginning today, we are pleased to announce that data classification labels are generally available, giving admins yet another way to enhance their security posture.

![](<https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEh9jxeQ8fSNkslr2Q1RPYo9N1JsFa1OdZzBP_pv2aXmoy6axob8GYUn_kuwTsi6bCWIYKx7mVoDJJXsqFtnvmYz1MQ-oN1zCBwBKE_2BKukNgrEQZ9l-xwZrzcH2HmdJcvjjqXUJA9YEDPaaI-gxYn568kDzoCHtS-f0wm4nC8zMjzJBYB-1ROa5MAcPEw/s16000/inline_reply_dlp_75%20(2).gif>)

### Who’s impacted

Admins and end users

### Why it matters

Data breaches are increasingly common and costly across all organizations, including enterprises, public sectors, and government institutions. By extending data classification labels to Gmail, Google Workspace offers admins a more comprehensive and integrated system for protecting sensitive information.

Admins can create custom labels or leverage existing Drive labels within Gmail, enabling classification of emails based on department, document type, sensitivity, and more. This allows for the creation of targeted data protection rules, such as blocking the sending of internal-labeled emails to external recipients or automatically applying a confidential label to messages containing sensitive financial data.

The instant application of auto-classification and DLP rules in Gmail provides immediate feedback to users, educating them on data protection policies and allowing them to rectify issues before emails are sent, ultimately minimizing data breaches and improving overall data security.

Finally,availability on mobile devices provides a comprehensive experience, ensuring data is protected and labeled across all user devices, whether users are sharing and accessing information from desktop devices or from mobile devices on-the-go.

### Additional details

To further enhance the data classification labels experience, [instant application](https://workspaceupdates.googleblog.com/2025/03/gmail-data-loss-prevention-rules-classification-labels-now-applied-instantly-.html) of DLP rules and actions triggered by classification labels will soon be generally available on mobile devices. We anticipate that this functionality will be available in May – we’ll share an update once we have more information.

### Getting started

- **Admins:** 
- If you've been using classification labels since the open beta period, there are no changes to your experience.
- If you’re new to Gmail classification labels, they can be enabled at the domain, group level, or individual user level. You also have the option to enable existing classification labels used in Drive for use in Gmail. The Label Manager tool can be accessed by going to *Security > Access and data control* or admin.google.com/ac/dc/labels in the Admin console.  Visit the Help Center to learn more about getting started with [classification labels](https://support.google.com/a/answer/9292382?hl=en&ref_topic=13128179&sjid=10103587203252669323-NC), [Gmail DLP & automatic classification labels](https://support.google.com/a/answer/15517856?sjid=10103587203252669323-NC), and [preventing data leaks in email and attachments](https://support.google.com/a/answer/14767988?sjid=10103587203252669323-NC).

![](<https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhMwFcFMlIg5W7vl1eSYL3tlGuxbfk9IBfhKXIJFBHfTjc10q3J7HuhxhoithSxS0SywzFdb0yduLMIn29AcPmMvf-TYkMVB6ZD6bunAovPDPrls3__P5PgYz8J1_gsjbEgQlGIoI-8t8Vj_a-6JzOE4g4Pivgg14A2PIrrr2qvsSTJsDOVbGcycLSoM_g/s16000/6YEv5PBq6LNd7b3%20(1).png>)

*The Label Manager tool can be accessed in the Admin console by going to Security > Access and data control*



- **End users:** Depending on the data loss prevention rules configured by your admin, you may see a dialog letting you know that your message cannot be shared and how to fix your message so it can safely be shared. Visit the Help Center to learn more about [classification labels in Gmail](https://support.google.com/mail/answer/15550077).

![](<https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjjmvhFWAE5YISnLfu8ar_qxIZPTAcVRNsqxmn9FM6kxRQ6Ng1n_Yiop25FDIE4qhpge7jN3by1bhfYvz4kiqvGw0DRexP9QeKqYePaMzEjhJE4xocSxAyNsBvjaRWFirYbA_4AKZin-LR1r0Y5skrIis54iMP7VGor9fyvkNlZ7GtUr9qenmTq-TAsjmQ/s16000/unnamed%20(45).png>)

*Users can apply classification labels to a message, according to the organization’s data governance policies*

![](<https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEg2MGIlYswSl16pPHvXPDQ8UyAqKhaxt67g8n59N2FXo_a-pfvGpUc25GJ5fAU4oOAuqxjxnVBlDR24oyd-Rp2ZZMxPgoRDsT1tZaOapVbiMpv3AeSHZ5FlK1b0BSJFhuZD9EmmodeJO73FO_CRjO-chfGxuB5V-puChu7FzRhAeSajNuggTddpwR9kAHo/s16000/unnamed%20(44).png>)

*Classification labels on mobile when composing a message and reading a message*

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on April 23, 2025

### Availability

**The Label Manager and manual classification is available to Google Workspace:**

- **Frontline** Starter and Standard
- **Business** Standard and Plus
- **Enterprise** Standard and Plus
- **Education** Standard and Education Plus
- **Essentials**, Enterprise Essentials, and Enterprise Essentials Plus

**Data loss prevention rules with labels as a condition or labels as an action are available to:**

- **Enterprise** Standard and Plus
- **Education** Fundamentals, Standard, Plus, and the Teaching & Learning Upgrade
- **Frontline** Standard
- **Cloud Identity Premium** (in combination with a Workspace Edition that includes Gmail)
