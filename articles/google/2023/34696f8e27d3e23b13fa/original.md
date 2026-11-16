# Improvements for client-side encryption in Gmail

Source: https://workspaceupdates.googleblog.com/2023/06/improvements-for-client-side-encryption.html

### What’s changing

We’re introducing two new features for client-side encryption in Gmail which will help you quickly identify ineligible recipients and any attachments that may be blocked:

When you’re composing a Gmail message using client-side encryption, any recipient who is not able to receive encrypted messages will be denoted with a red chip. The email will not be able to be sent until those recipients are removed.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiGU0OpbukSrDKdRonHJAQP6uqdJ5EGnghWZVmiQoQ9Z9nuLGwXk_-UKfRyVeOkItr1z3cltTdpHk4X0ZQp1UoDOr_JG_pJbF9NlfnEN4-qgnN082hrtMmBV4pwWWrGunYcFlMVth5Bo5ZZS3CUscO9-fJegi0p33cVfqQEbz7H_BaHnKpWYGuZB_3yqPA/s16000/2.png)

*Email recipients who cannot receive encrypted messages will be highlighted in red.*

Gmail blocks attachments that may spread viruses, like messages that include executable files or scripts. If you receive a client-side encrypted message in Gmail, we’ll automatically check if any attachments are [blocked file types](https://support.google.com/mail/answer/6590). If there are blocked file types, you’ll see a warning banner and you won’t be able to download the file.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjYgvUzGWeLB-XeWJ2_SQyYP6t10yE_njg3c_FR9YboUUg4aaXaAW9aD0eNO6qYlCjJnHg2ZV21hyPj5d1eEUz1jQ19tKa3c9X-3OIgwXjuNacVITTw5Ldn8P6oC9qfIW6aW07mEtEfTXrusKEDgTLJlSVD2FjcJoJFmqx3UqvN0vBhGQskakmiuq-NYeI/s16000/1.png)

*You'll see a warning banner if you receive an email with a blocked attachment type*

For more information on client-side encryption in Gmail, check out the [Workspace blog](https://workspace.google.com/blog/product-announcements/gmail-and-calendar-client-side-encryption) and [our original announcement](https://workspaceupdates.googleblog.com/2022/12/client-side-encryption-for-gmail-beta.html).

### Getting started

- **Admins:** Visit the Help Center to learn more about [setting up client-side encryption for your organization](https://support.google.com/a/answer/13069736).
- **End users:** 
- If enabled by your Workspace admin, to add client-side encryption to any message, click the lock icon and select additional encryption, and compose your message and add attachments as normal.
- If you include a recipient in the “To” or “CC” fields who cannot receive an encrypted message, their email address will appear as a red chip.
- Visit the Help Center to learn more about [Gmail Client-side encryption](https://support.google.com/mail/answer/13317990) and [blocked file types in Gmail](https://support.google.com/mail/answer/6590).

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on June 30, 2023

### Availability

- Available to Google Workspace Enterprise Plus, Education Plus, and Education Standard customers
