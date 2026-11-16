# Calendar email notification logs in Admin Console

Source: https://workspaceupdates.googleblog.com/2017/05/calendar-email-notification-logs-in.html

When users collaborate using Google Calendar, they depend heavily on email notifications that are generated while they manage events and calendars. For example, event invitations, event updates, RSVPs and calendars sharing can all generate email notifications that are sent to event guests or calendar subscribers.


Sometimes these notifications are inadvertently triggered by third party calendar clients or go missing (because of incorrectly configured Gmail filters, accidental email deletions, etc.) With this launch, we’re exposing calendar email notification logs in the Calendar audit section of Admin Console, so you can easily investigate issues related to calendar email notifications. Each log entry provides insights on the type of calendar notification, its sender and its recipient as well as information on the calendar client that triggered it. You can also obtain the notification’s Message-ID which can be cross-referenced with the [Email Audit logs](https://support.google.com/a/answer/2618874), in order to confirm whether the notification was successfully delivered to its intended recipients. [See our Help Center](https://support.google.com/a/answer/6110475) for more information on the new calendar notification fields.


![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhxuBCj_VKSTZW_-LonR4bQ56lGEj16oSskL-v1iwDOudSXk45wPch5y8ncEdTMrL0yxS1KdJbNUAPmO15por51bL33xRpfgZxQaBBUOiD00lANwE5JZWVC3bLL6Lriu98zB6nyAeWw3vc/s1600/Calendar+Email+Notifications.png)



We hope that by enriching the existing calendar audit logs, we will make it easier for helpdesk admins to troubleshoot issues for their users.


**Launch Details**

*Release track:* 

Launching to both Rapid release and Scheduled release.


*[Editions](https://support.google.com/a/answer/7126147):*

Available to all G Suite editions


*Rollout pace:* 

Full rollout (1-3 days for feature visibility)


*Impact:* 

Admins only


*Action:* 

Admin action suggested/FYI
