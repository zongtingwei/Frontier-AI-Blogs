# Threading changes in Gmail conversation view

Source: https://workspaceupdates.googleblog.com/2019/03/threading-changes-in-gmail-conversation-view.html

### What’s changing

We are launching some changes to how Gmail threads messages when you have conversation view turned on. Previously, Gmail would thread together messages when either of the two conditions below are true:
1. A message is sent in reply to another
2. A message has:
3. The same sender or recipients,
4. The same subject,
5. And is sent within one week of an earlier message in the thread.

With this change, we’re adding the requirement that an incoming message’s Reference header, if present, must reference IDs of previous messages in order to thread (see image below for example). This means that if you receive two emails with the same subject from the same sender, these emails will not be threaded together unless one explicitly references the other.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhWbHv1X8S_43NOXZT6ydmLfvu9-442BIbQaVL4w6Uz-n_bf0VJj7TvOx1o9pYVqkshIEHWtTrl9P8-_nXYbLnZ7Ivx7BJ7I4k59Gcj9kPNuB9k28MntteLg28BcKVAqHXGb7neWRIep00/s640/Threading-header.png)

### Who’s impacted

End users
### Why you’d use it

This change helps to make sure that messages are only threaded when there is a definite relationship between them.
### How to get started

- **Admins**: No action required.
- **End users:** No action required. You’ll see these changes roll out on Gmail on the web and on mobile apps.

### Additional details

If you are managing a system that sends email notifications to users and want your emails to be threaded in Gmail conversation view, then you have to ensure that your notifications:
- Have the same subject
- Have reference headers that reference IDs seen earlier in the thread, or have references headers that consistently refer to the same message ID

Additionally, if you don’t want your messages to be threaded in Gmail, you can either have different subjects or send each message with a unique References header value that will never match another message.

### Helpful links

### Availability

**Rollout details**

- [Rapid Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on March 29, 2019
- [Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting on April 12, 2019

**G Suite editions**

Available to all G Suite editions

**On/off by default?**

This feature will be ON by default.


**Stay up to date with G Suite launches**
