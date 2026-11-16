# New graphs for metrics over time in Meet Quality Tool 

Source: https://workspaceupdates.googleblog.com/2021/09/new-graphs-for-metrics-over-time-in-meet-quality-tool.html

### What’s changing

We’ve added detailed metrics over time for endpoints in Meet Quality Tool, which will help admins perform more advanced troubleshooting. When clicking any endpoint in the meeting timeline, admins can now view charts showing:

- Average CPU usage,
- Connection delay,
- Microphone audio level (what is heard at the user's location),
- Received audio level (audio from others),
- Sent video packet loss,
- Received video packet loss.

When viewing metrics for meetings that are still in progress, you can refresh to see a timeline and metrics with near-real-time values.



**Please note:**The available metrics for any given endpoint depend on which device and Meet client was used for the connection.

### Who’s impacted

Admins

### Why it’s important

There are many factors that can affect the quality of a meeting — by providing detailed information and metrics of those factors overtime, admins can more effectively analyze and troubleshoot issues and therefore improve the quality of meetings for their users.

For example, the graph below shows a user who experienced a loss of video during a meeting.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiZcMOuZ-pDcRQftkhngymCqaa0FvGoUg8e0AiE-zlakZ7vXn3TnHAUhJNNeM3yVt3iq_m0Ub8uRuzVtRRpjVSOVfNhxKL0N7-MJj6C36nzbuxrZDLpvL6-S5olffv-SmpSgSdH3iu55Y4/s16000/unnamed+%25284%2529.png)

The admin can further drill down into the metrics and see that the exact time of the video loss corresponds with the loss of the user’s network connection. Using these metrics, the admin was able to quickly diagnose this as a temporary network connection issue.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiBtwa-n1Fa1GDYX057tj96s3PsCkqlDYDbWzty_cBfUIRwiW24IdUs2EYyr9wpsv5jKeBQv6fuI6AOPzSh-ZGsUNBWkAqXlM18a_QAr66ksjKDdUOwe0RPotOiwFV1uzv1dxYDdjcHDps/s16000/unnamed+%25285%2529.png)

### Getting started

- **Admins:** These metrics are available by default when viewing a meeting in the Meet Quality Tool. Visit the Help Center to learn more about [tracking meeting quality and statistics](https://support.google.com/a/answer/9204857?hl=en#zippy=%2Csee-information-and-filter-data%2Creview-meeting-statistics-and-details) and [troubleshooting issues with Google Meet](https://support.google.com/a/answer/7582554?hl=en&ref_topic=7302695).
- **End users:** There is no end user impact. Visit the Help Center to learn more about [troubleshooting issues with Google Meet](https://support.google.com/a/users/answer/9873039).

### Rollout pace

- This feature is available now.

### Availability

- Available to all Google Workspace customers, as well as G Suite Basic and Business customers
