# [Pre-announcement] Drive sharing notification improvements to support Gmail smart hosting

Source: https://workspaceupdates.googleblog.com/2016/11/pre-announcement-drive-sharing.html

Starting on November 28, 2016, some small but important changes are coming to the way that Google Drive sends notification emails. Your users will not see any visible changes, but if you use [Gmail's advanced smart hosting features](https://support.google.com/a/answer/2368131), then you may notice a difference in the way new emails are archived or filtered by your mail solutions. 



**What's changing:**

- Google Drive will no longer store a 'courtesy copy' in the mailbox of the sender. Gmail's [comprehensive mail storage feature](https://support.google.com/a/answer/3547347) will now place a copy of Drive sharing notification emails in the sender's Sent folder.
- If you use smart hosting (through an [outbound mail server](https://support.google.com/a/answer/178333)), you can now capture and deliver these emails through your preferred mail gateway.
- If you previously relied on outbound gateway settings to route Drive notifications, you can now use [content compliance rules](https://support.google.com/a/answer/1346934)or [sending routing rules](https://support.google.com/a/answer/2368131) to route these messages, making it consistent with other mail routing features.

**What's not changing:**

- The "from" field is not changing. It will continue to be the sender when the recipient is a group, or [drive-shares-noreply@google.com](mailto:drive-shares-noreply@google.com)in all other cases, as it is today.
- The message header fields are not changing. The envelope sender will still be \[string\]@[doclist.bounces.google.com](http://doclist.bounces.google.com/), not the actual account of the sender.
- Request access notifications will not behave differently.

These changes will roll out to G Suite customers over a few days, starting on November 28, 2016.


**Launch Details**

*[Release track](https://support.google.com/a/answer/172177):*

Launching to both Rapid and Scheduled release 


*Editions:*

Available to all G Suite editions 


*Rollout pace:* 

Full rollout (1–3 days for feature visibility) 


*Impact:* 

All end users 


*Action:* 

Change management suggested/FYI 



[**Launch release calendar**](https://gsuite.google.com/whatsnew/calendar/)

[**Launch detail categories**](https://gsuiteupdates.googleblog.com/2015/07/google-apps-launch-announcement.html)

[**Get these product update alerts by email**](http://feedburner.google.com/fb/a/mailverify?uri=GoogleAppsUpdates&loc=en_US)

[**Subscribe to the RSS feed of these updates**](http://googleappsupdates.blogspot.com/atom.xml)
