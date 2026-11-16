# New controls for displaying sender attribution for shared mailboxes

Source: https://workspaceupdates.googleblog.com/2020/01/sender-attribution-controls-gmail.html

### What’s changing

We’re adding new controls for how the “Sender Attribution for Shared Mailboxes” is displayed. Currently, sender attribution is always enabled — this will remain the default setting unless disabled by the admin or the end user.
For end users, there’s a new setting in Gmail where you can specify what information is included in the email header of messages sent by delegates.

For admins, there’s a new setting in the admin console that allows you to hide all attribution for shared mailboxes in your domain or organizational unit (OU).

**This will override and disable the user setting in Gmail.**

### Who’s impacted

Admins and end users

### Why you’d use it

Organizations use shared mailboxes in Gmail in multiple ways. For example, if an executive admin is responding on behalf of a CEO, from the CEO’s mailbox, sender attribution makes it clear who specifically drafted and sent the email.
Or, if you use an info@company.com mailbox to communicate with customers, customers will view all responses as equally valid, without knowing whether they were sent by sally@company.com, or jim@company.com.

With these new settings, you can now control and customize how attribution is handled for your domain, by OU, or on an individual user level.

### Getting started

**Admins:**Sender attribution is on by default and can be disabled at the OU or domain level. The new setting can be found in the Admin console under

*Apps > G Suite > Gmail > User settings > Mail Delegation*. Note that the default setting will be “Allow users to customize this setting” and “Show the account owner and delegate who sent the email.”

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgE29EAJs6j37A-xia-57_PxPHcQp55qtcoBqSnCEP21QW-0tTmI7z2CEzcRC7fbsks6nL1xC1FSnwly88WJ63ymtt5rR0NTv2u1n0lRAoZA0Lmmovl9e5pYUaH5B5E46W9hwU3eL4pweA/s640/sender1.png)

Settings for Mail Delegation in the Admin console

**End users:**Sender attribution is ON by default. You can view and set sender attribution parameters by going to

*Settings > Account > Grant access to your account in Gmail*. If your admin has hidden sender attribution for your domain or OU,

**no action can be taken.**


![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhUHUl4jVJIMIPgLbhJgyvfQyVLWqR2dwSKNGcmWKgISeoqchDtm_bJxBXJAP06XnkjsvmS5VqrV1hXpuIrShG9fnteWJiMS672WeffY2GuNM8CclMhSzM50Rm_E8yn9LfVrBtk_MR4kyA/s640/sender2.png)

*End user settings for sender attribution in Gmail*



![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi9FYUfiBO_08ebYWRRvAUIrFNNjw7ec743RjkWZLnon9gd8aFhyphenhyphenl9SKBe5G3C7FlVq1R9NpWfV-z2FSjpiGu_-4bksEGaJUKKTke2b7qDyTRlbtQAIHz5bSQYHUF239VtQABXHVbMaeBI/s640/sender3.png)

*If disabled at the OU or domain level, end users can take no action in Gmail*


### Rollout pace

- [Rapid Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on January 7, 2020
- [Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on January 7, 2020

### Availability

- Available to all G Suite customers
