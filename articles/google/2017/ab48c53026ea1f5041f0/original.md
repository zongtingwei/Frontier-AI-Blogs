# Admin console tools to better manage Google Calendar events of former employees

Source: https://workspaceupdates.googleblog.com/2017/09/admin-console-tools-to-better-manage.html

Managing the ownership of a former employee’s calendar events and ensuring that calendar resources don’t remain booked by their stale events are challenging tasks for admins. When an employee leaves an organization, you can either [delete their account](https://support.google.com/a/answer/33314) or [suspend it](https://support.google.com/a/answer/33312) for a certain amount of time before deleting it.


Today, we’re introducing a new set of tools to better assist admins with managing former employees’ calendar events, which will help you streamline your company’s employee exit workflows.


**When you delete a user**, you can choose to transfer their future events to a new owner and optionally, release the resources that these events occupy. This ensures continuity of the scheduled events with an active employee who can continue managing them. You can change ownership of an employee’s events via the [user deletion flow](https://support.google.com/a/answer/33314), by navigating to *Apps > G Suite > Calendar > Manage User Data*, or via the [Data Transfer API](https://developers.google.com/admin-sdk/data-transfer/).


![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgzTSjhqVwtCzK-bLeiwaU-qvJlzNETuwqxo1ofkTVK9f8HY_tSQCnv0hyYiUnC4DXPqu_iiWv1zPhW3HeDVFwRbx8xCbbYaEH-VMXwqddv4i-ObuEbdY8xjwWK9HxACmf34E8LtZ16a2s/s640/UserDeletionFlow.png)


If you choose not to transfer events upon user deletion, it is recommended that you opt in to have Calendar automatically cancel future events for all deleted employees, 21 days after the deletion. This will ensure that no unmanaged future events remain in the calendars of guests and resources. To opt in for automatic cancellation, navigate to *Apps > G Suite > Calendar > Manage User Data*.


**At any other time** (e.g. after a user’s suspension), you can manually initiate event transfer, event cancellation or resource release of future events, by navigating to *Apps > G Suite > Calendar > Manage User Data*.


![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiNnusUsssgPEPTR9yw8eTECvS5gEwS_yFpLDm7IFg3K_2hvhc5sHpy7anBG0j2xSVdh3GuVETAd5hDci4_hO_B3LOw9uimNRzS12dWNSOMzbQR3ki4R6X4NZpoXd4NH51Z3tuwlrDcGg4/s640/ManageUserData.png)


Please note, this service is available to Super Admins and to admins who have the Data Transfer privilege.


For more information, please visit this [Help Center article](https://support.google.com/a/answer/7399420).


**Launch Details**

*[Release track:](https://support.google.com/a/answer/172177)*

Launching to both Rapid Release and Scheduled Release


*Editions:*

Available to all G Suite editions

*Rollout pace:*

Extended rollout (potentially longer than 15 days for feature visibility)


*Impact:*

Admins only


*Action*:

Admin action suggested/FYI


**More Information**

[Help Center: Manage Calendar events for suspended or deleted accounts](https://support.google.com/a/answer/7399420)


**[Launch release calendar](https://gsuite.google.com/whatsnew/calendar/)**

[**Launch detail categories**](https://gsuiteupdates.googleblog.com/2015/07/google-apps-launch-announcement.html)

[**Get these product update alerts by email**](http://feedburner.google.com/fb/a/mailverify?uri=GoogleAppsUpdates&loc=en_US)

[**Subscribe to the RSS feed of these updates**](http://googleappsupdates.blogspot.com/atom.xml)
