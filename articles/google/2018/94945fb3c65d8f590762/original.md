# Manage app runtime permissions on Android devices with Google Mobile Management

Source: https://workspaceupdates.googleblog.com/2018/02/manage-app-runtime-permissions.html

We know that to best protect your organizations and better serve your employees, you need increased control over the applications running on their mobile devices. With this launch, we’re doing just that. Going forward, G Suite admins can manage permissions that Android apps request at runtime, as opposed to at installation time (also known as “[runtime permissions](https://developer.android.com/training/permissions/requesting.html)”). **Note that this feature is only available for apps running in work profiles or on company-owned devices.**


Generally, an app requests permission at runtime when it’s attempting to access sensitive data, like a user’s location, contacts, calendar, microphone, or storage.  These permissions have to be explicitly granted by the user at that moment, and not just when the app is installed. See below for an example.


![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiWazFnvu-yqY7KrHBmb-L96s2j83mX3eA4jPmiymM4DRwWsD4AeSk47aARRXrbZhFO-RatQ8C20QeDyCRbrWwmnhh5qAE7pNE7Vg74Je6CaPY-QmfBi48aKD6i3834H8BXZ2Kun8trNcM/s640/Runtime+1.png)


To help you better manage runtime permissions for Android apps\*, we’re introducing two new settings in the Admin console for customers using [Google Mobile Management](https://support.google.com/a/answer/1734200).


The first will give G Suite admins three options for management of all runtime permissions on all Android apps: (1) allow runtime permissions automatically, (2) deny runtime permissions automatically, or (3) prompt the end user to choose whether to grant runtime permissions. The last setting is the default; it can be changed in the Admin console under Device Management > Android Settings > Apps and Data Sharing.


![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjKBA6nHo8XO18Kwl9m1HhI-TWPQtlevTEuQWuMS-vHXttDGQmIHaC6W2DgoGe4lYz2Y9tpT6f5oNM9WgOuF103_VYjki9-A3X-N0HGUO7BHyCyWI8Wf-wHWyAKOaAJwcGyP_RVNogf0tU/s640/Runtime+2.png)


The second setting can be found under the App Distribution and Configuration options provided when an Android app is whitelisted. This setting will allow admins to manage runtime permissions for that *specific* app. For example, an admin can forbid the app to access the device’s location or contacts. Where there are conflicts, this setting will take priority over the app-wide setting mentioned above.


![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgENuqBvVgJPTFRH_AbVdaEjd8As8Y-5iL3F819XPYPolhktwFDHKUsKu_J4lgWr92EEIrDFOAkvHUcgCtA7C5piBCpzpN_k0LTqABSMVX9nmhXHDl2E8PggPuurx_0uZz3onDuJP-WqDw/s640/Runtime+3.png)


![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi1jQwSL6nNpCylutVPB53BQUXi_9TEYVbN3SloJwjhChgy8KNuLOcZ6uDZe0rRqsRHZVQlLEgakY5W1Zyh1mEejmmwYN-m1UV-MZk17ucfakKa9rA2yqNq8kw0RJmvx_j9cqjUQ9iQnv0/s640/Runtime+4.png)


**\*IMPORTANT:** Android apps will only request permissions at runtime if the device is running Android 6.0 (Marshmallow) or higher and the app itself targets API level 23 or higher. The second setting mentioned above will be greyed out in Admin console if the app doesn’t target API23+. If you’re unsure of whether an app will request runtime permissions, we recommend contacting the app developer.


**Launch Details**

*[Release track:](https://support.google.com/a/answer/172177)*

Launching to both Rapid Release and Scheduled Release


*Editions:*

Available to all G Suite editions


*Rollout pace:*

Gradual rollout (up to 15 days for feature visibility)


*Impact:*

Admins only


*Action:*

Admin action suggested/FYI


**More Information**

[Help Center: Manage apps on mobile devices](https://support.google.com/a/answer/6328701)

[Help Center: Apply settings for Android mobile devices](https://support.google.com/a/answer/6328708)



[**Launch release calendar**](https://gsuite.google.com/whatsnew/calendar/)

[**Launch detail categories**](https://gsuiteupdates.googleblog.com/2015/07/google-apps-launch-announcement.html)

[**Get these product update alerts by email**](http://feedburner.google.com/fb/a/mailverify?uri=GoogleAppsUpdates&loc=en_US)

[**Subscribe to the RSS feed of these updates**](http://googleappsupdates.blogspot.com/atom.xml)
