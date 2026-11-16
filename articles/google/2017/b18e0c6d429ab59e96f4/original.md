# Upcoming change: Admins now have more control over Profile fields, and changes to the Contacts On/Off setting

Source: https://workspaceupdates.googleblog.com/2017/05/upcoming-change-admins-now-can-control-profile-edits-and-directory-settings.html

Update Aug 4: This rollout has begun and will be going live gradually over the coming days. Apologies for the delayed rollout


-------


Update 6/26: This rollout is being rescheduled to late July in order to further improve the speed of account profile updates. Apologies for any inconvenience this might have caused you. We will update this blog post once it's live. Please continue to monitor the [What's New calendar](https://gsuite.google.com/whatsnew/) for updates.


-------


On June 26, 2017, we’re releasing some changes that will bring user profile management under the direct control of G Suite admins, starting with the *Name, Photo, Gender,* and *Birthday* fields. Whereas end users could previously only edit these fields if they had upgraded to Google+, these new controls let admins decide which profile fields can be edited by end users, independent of Google+ status. Additionally, we are renaming the Contacts setting to **Directory** in order to better describe the functionality and, as such, the Contacts on/off setting within it will be removed.


**More about this change**


If you want to enable or disable your users’ ability to modify their *Name, Photo, Gender,* or *Birthday*, you can now do so from the Admin console. You will continue to be able to set these fields directly yourself where supported in the Admin console, or sync values using [Google Cloud Directory Sync](https://support.google.com/a/answer/106368).


![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEg8A-mJ6UHSFXZRWQJ6qCPKmxk5-h6dxA7RSEt2vl1H4HNQSOlxwDRxKvCdPiRM6OGRRdo36L8TsQWgtY6ZLg3Tukcn4-sqTyRS7SkHuFoUJrxhuxabPN-h2SAxvHMAyGo73Onc2IERbNk/s1600/Directory+in+Admin+console.png)

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhrh6NjiPnZIjSIn8L2aIitR5X5edOYnIDucZDlW_sbgBlmrmDCepb7YBOtOKVjQwZtWwheKoTfX4NKpAYTRZWCH1T7vrDjMa1H9vGKhVCmlZcKHBBLyCJL8ub6KwryTt17APihiliEjbs/s1600/Disable+name+editing+prompt.png)




*Profile editability can be toggled for your entire domain or by [organizational unit (OU)](https://support.google.com/a/answer/182537).*

Editability settings are respected across Google. Once editability is enabled, your users can modify their profile information from My Account, About Me or other surfaces where profile editing is supported. If editing is disabled, users will be directed to you, the administrator, if they need to make changes.


![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjbZBYv4hGXlPc93rGjmJdpo95RHdmN_waWY0QX7I-GEJ-m-vSpwL3R1BO-tZvdF6jPpOEwUuCgUOAyD6zi2uqqU-6b0CMVawT3s7qfkfOdg1SxKJGJ_reTpR6XqEigvyqiILexETwplKo/s1600/About+Me+page.png)



This is the first in several launches that will grant admins better control over the editability of user profile data. Stay tuned for additional profile, directory, and contact management improvements in the future.


**Service setting for Contacts On/Off:** As part of this launch, we are removing the Contacts service on/off setting from the Admin console starting on **June 26, 2017**. Today, this setting only controls access to the Web contacts manager at <u>contacts.google.com</u>. It does not control any other user access to contacts, such as the contacts manager in Gmail, the [Contacts Preview](https://support.google.com/a/answer/6377091), API access to contacts, or the Directory functionality.


Once the Contacts on/off setting is removed from the Admin console, we will retain the the Web contacts manager on/off preference you’ve already specified. Please review whether this setting needs to be changed, and if so, make such change in the admin console before June 26, 2017 if required.

You can [review your own Admin console settings from the Admin console](https://admin.google.com/AdminHome?fral=1#AppDetails:service=Contacts).


Contacts on/off controls access to Contacts on/off does not control access to Web Contacts Manager at contacts.google.com - Web Contacts embedded in Gmail
- Web Contacts Preview
- API access to contacts
- Directory functionality, including autocomplete



When Contacts Preview [eventually replaces](https://gsuiteupdates.googleblog.com/2016/03/enable-new-google-contacts-for-your.html) the current Web contacts manager, the setting will no longer have any effect, and will be fully deprecated.


**Default editability settings:**  At launch, editability behavior will be consistent with pre-launch behavior. For example, if Google+ was disabled for an Organizational Unit, which restricted editing pre-launch, then your editability settings will be “off”, not allowing users to edit their name, gender, photo, or birthdate. For domains with Google+ enabled, we will respect and migrate over the name editability control that existed in the Google+ settings. This design choice was made to keep the impact to your domain minimal, giving you flexibility for when you’d like to make changes.


Current OU/User status Profile editing default G+ enabled, name editing disabled Name editing disabled. Other fields enabled. G+ enabled, name editing enabled Editing enabled G+ disabled Editing disabled Newly created domain after launch Birthdate editing enabled. Other fields disabled. 


**Special behavior for Education domains:** Education domains will not have an editability control for birthdate. For those domains, birthdate will never be editable by end users, except in the Google+ upgrade flow, if Google+ has been enabled.

**Special behavior for domains with existing profile photos:**  Some domains have users with profile photos, despite not having G+ enabled. Those domains will have photo editability enabled on launch, in order to not interfere with existing photos. Admins may change the setting after launch.


**Launch Details**

*Release track:* 

Launching to both Rapid release and Scheduled release on June 26 2017

*Editions:*

Available to all G Suite editions

*Rollout pace:*

Gradual rollout (up to 15 days for feature visibility)

*Impact:*

Admins and all end users

*Action:* 

Change management suggested/FYI


**More Information**

[Help Center: Managing directory profile changes](https://support.google.com/a/topic/20016)



**[Launch release calendar](https://gsuite.google.com/whatsnew/calendar/)**

[**Launch detail categories**](https://gsuiteupdates.googleblog.com/2015/07/google-apps-launch-announcement.html)

[**Get these product update alerts by email**](http://feedburner.google.com/fb/a/mailverify?uri=GoogleAppsUpdates&loc=en_US)

[**Subscribe to the RSS feed of these updates**](http://googleappsupdates.blogspot.com/atom.xml)
