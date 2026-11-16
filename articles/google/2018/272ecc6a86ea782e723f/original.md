# Let Google Calendar intelligently suggest rooms for your meetings

Source: https://workspaceupdates.googleblog.com/2018/07/let-google-calendar-intelligently.html

Earlier this year, [we announced](https://www.blog.google/products/g-suite/new-ways-help-teams-work-faster-and-smarter-g-suite/) a new feature in Google Calendar that, using Google AI, can automatically suggest rooms for your meetings based on the locations of the guests. We’re now releasing this feature along with new and easier ways to update the main work locations for users in your domain.


**Assign main work locations**

As an admin, you can add main work location information for all users. Main work locations are the office / building location where the user spends most of their time or has their main desk or team. For users without a primary office building, the work location can be set to “Working remotely.”


If you know the work locations of all your users, you can update this information via [GCDS](https://tools.google.com/dlpage/dirsync/) or the [Directory API](https://developers.google.com/admin-sdk/directory/v1/reference/users).


If you don’t have users’ locations, you can instead let employees set their own location. Simply go to the Admin console and click *Apps > G Suite > Settings for Directory > Profile editing* and select "Work location."


![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEg4XzrMmUI9r7jtTWA_A5QqQsXhQIS1A1g0_Epee6Kbpp4YaaTTWmEZWGNnoDh4YwCLvBuiN7FNjQArKynhe-3ifINebbcAVzw5MmcjEVzZ89OQikylFZsxlsXhd0_bEvpHzgnrNiEAFSw/s640/Profile+Editing.png)


With this setting enabled:


- **Calendar will try to infer users’ locations**. Based on previous room booking activity, Calendar can infer the user’s building and floor and set it automatically. It can also detect changes in room booking behavior and infer when the work location has changed (i.e. the office has moved) and suggest that the user update their location.
- **Your users can update their main work locations themselves.** Users can set and update their own location in Calendar settings.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEh8rsk2-MRiQ11BexuUKakQzphwFAJABoebCT2xachrcvVbK5GYsnJxR-JAtqy2zmedNzOeMO7K-NJXWpFLPXXK2y56XtPmFepx-VWVSkNyeoOlPGlJKWg3sZT2fRdGcdFzA8jpXblL_FE/s640/User+Locations.png)


Please note, you must have already [entered building and floor information](https://support.google.com/a/answer/1033925) for your domain to input users’ main work locations.


**Automatic room suggestions**

Automatic room suggestions can help meeting organizers book courtesy rooms for all guests in any location, removing friction and creating peace of mind when planning meetings. Once user locations have been added, these users will instantly start seeing the room suggestions.


This launch includes a new, enhanced room and resource booking tab that will intelligently suggest the best available room for each attendee. This suggestion is based on the individual attendee’s building and floor location, previous booking history, audio/video equipment needs, and room capacity requirements.


In this tab, users will see the criteria that was considered when suggesting a room. They can adapt this criteria to fit their needs.


![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhNwOVUUsldW4uUZ1BFd9d2SkYYd7eyoit0AGvkqaVOF8AQhliyXT5SO_I84UcJ_K58zAlZDLC9A-SlNnF1hNx-jyMIjAvumt7wKYgwjz6HL7sLsFV6C4AU_2qdBGSvNzyxHgjDqq8QGOU/s640/CalendarSuggestedRoom.gif)



To unlock this feature, admins [need to add detailed meeting room information into Calendar](https://support.google.com/a/answer/7540850) and users must have a work location set.


For more information on automatic room suggestions, check out the [Help Center](https://support.google.com/a/topic/9201).


**Launch Details**

*[Release track:](https://support.google.com/a/answer/172177)*

Launching to both Rapid Release and Scheduled Release


*Editions:*

Available to all G Suite editions


*Rollout pace:*

Full rollout (1–3 days for feature visibility)


*Impact*:

Admins and all end users


*Action:*

Admin action suggested/FYI


**More Information**

[Help Center: Set up automatic room suggestion](https://support.google.com/a/answer/9025584)

[Help Center: Set up meeting rooms and calendar resources](https://support.google.com/a/answer/1033925)

[Help Center: Impact of adopting structured Calendar resources](https://support.google.com/a/answer/7540850)

[Detailed Guide: Structuring Google Calendar Resources](https://goo.gl/eYVQHz)

[The Keyword: New ways to help teams work faster and smarter with G Suite](https://www.blog.google/products/g-suite/new-ways-help-teams-work-faster-and-smarter-g-suite/)

[G Suite Updates: Coming soon: automatic room suggestions in Google Calendar](https://gsuiteupdates.googleblog.com/2018/02/coming-soon-automatic-room-suggestions.html)


**[Launch release calendar](https://gsuite.google.com/whatsnew/calendar/)**

[**Launch detail categories**](https://gsuiteupdates.googleblog.com/2015/07/google-apps-launch-announcement.html)

[**Get these product update alerts by email**](http://feedburner.google.com/fb/a/mailverify?uri=GoogleAppsUpdates&loc=en_US)

[**Subscribe to the RSS feed of these updates**](http://googleappsupdates.blogspot.com/atom.xml)
