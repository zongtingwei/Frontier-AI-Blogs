# Increased control over Google Drive file sharing

Source: https://workspaceupdates.googleblog.com/2016/01/increased-control-over-google-drive.html

When you share Google Drive files using Google Apps, we try our best to ensure that your recipients can actually access them. For instance, if you link to a Google Slides presentation in Gmail and that presentation hasn’t been shared with your recipient, we show you an option to share it before sending the email.


![](https://lh5.googleusercontent.com/q_jqDBVy1BMNVwzPmAkzPgyZ5cU54kiu_vEFCLU0K0duM7PTxbw-wMqkNuyAm0_yAOQxaO2rDVR_ly4xfnI53IapQS1qJLLVrgm2JvHxXcKBIlVzjFs-y1cOkyPHoDZirm02TQ7m)



We also do this if you “+” someone into a comment in Docs, Sheets, or Slides, if you add someone to a protected range in Sheets, or if you attach a Google file to a Calendar invite (provided the person on the other end doesn’t already have access).


We’ve heard from many Apps admins, however, that they want greater control over the sharing options their employees have in these scenarios. In response to that feedback, today we’re introducing new **Access Checker** settings in the Admin console (**Admin console** > **Apps** > **Google Apps** > **Settings for Drive** > **Sharing settings**).


If an admin allows external, public file sharing (i.e. they’ve checked the box next to **Allow users in XYZ domain to publish files on the web or make them visible to the world as public or unlisted files**), that admin will now be able to say which of the following three options their users will have when sharing files in the scenarios described above:


- **Option 1:** Recipients only, their domain, or public (no Google account required)
- **Option 2:** Recipients only or their domain
- **Option 3:** Recipients only


![](https://lh6.googleusercontent.com/BbIybqmC7f-FyRAczlmuz0Bzf34MxV4EkSSCyB_Yx-hQqMM6mCaq-ONTGBdAn0T1T_2UNiYXLrZkqTlYeTPa50LFXjU8AnMxWC3mJv50UKENz5YD-o3pOg9HB5O7bdHBzh377_xB)



For example, if an admin chooses option 1 and an employee in their domain attaches a Google Sheets spreadsheet to an event in Calendar, that employee will be asked if they want to share that spreadsheet with guests of the event only or one of two additional options: (1) anyone in their domain with the link (if all guests are in their domain), or (2) anyone with the link (if any guests are in different domains).


![](https://lh3.googleusercontent.com/B1gfbmXCtfZxiva-lCcV5_wT8HWTE7W-Oe0Va0u04tPps1XHfypthVhlrXTVooyB7BbAFvEFXBICxuQva0_tNXTnK2W7BlouHBmCnmg9VR8kZsd9Fhg8ekfXzgSoMn71pNDEKsQA)



![](https://lh4.googleusercontent.com/wtSOilMdwdlxb_bqgYVSRQ0u7jAWJDOEfiKlN4nhQwzFw0TlWkaCJZN9NLsLyPzJq67QTIpuYLDgYc5-LU9kcyBdLv09OrpAlAt09fwvRl-GhfdR_BP9b_4QxzYtDVG1AqnDDwzX)



At launch, for admins who allow external, public file sharing, “recipients only, their domain, or public” will be the option selected by default.


Alternatively, if an admin *prohibits* external, public file sharing, that admin will be able to choose which of the following two options their users see when sharing files in the scenarios described above:


- **Option 1:** Recipients only or their domain
- **Option 2:** Recipients only


![](https://lh6.googleusercontent.com/Xe85yC-Z5HE0YdmtGHgxS3uqn-8ZR7mGoG0Bhlyajff_U8B8lgLTn-CFT25DxiwRp5gPxGM_Kgt0W8c-IcjzkH08jj_4Wnn8y6rnrA7hLsAHetXWCVPAfUUPoTXcFJewVOJjLnwl)



For these admins, “recipients only or their domain” will be the option selected by default.


It’s important to note that the sharing options shown to users will be determined based on the settings in the **document owner’s** domain, which may not be the same as the settings in the domain of the person sharing the file. If someone tries to share multiple files and different policies apply to each (e.g. because the document owners are in different domains), we'll abide by the least permissive policy when showing options to users. 


Consider this example: a user tries to send an email with three files attached—one file allows public sharing, and two allow sharing with recipients only. In that case, we’ll only offer the option to share with recipients, as that option abides by the least permissive policy associated with the files being shared.


**Launch Details**

*Release track:*

Launching to both Rapid release and Scheduled release


*Rollout pace:*

Full rollout (1–3 days for feature visibility)


*Impact:*

Admins and end users


*Action:*

Admin action required


**More Information**

[Help Center](https://support.google.com/a/answer/60781)


*Note: all launches are applicable to all Google Apps editions unless otherwise noted*


[**Launch release calendar**](http://whatsnew.googleapps.com/)

[**Launch detail categories**](http://googleappsupdates.blogspot.com/2015/07/google-apps-launch-announcement.html)

[**Get these product update alerts by email**](http://feedburner.google.com/fb/a/mailverify?uri=GoogleAppsUpdates&loc=en_US)

[**Subscribe to the RSS feed of these updates**](http://googleappsupdates.blogspot.com/atom.xml)
