# Secure corporate data on employee iOS devices with managed apps

Source: https://workspaceupdates.googleblog.com/2018/08/secure-corporate-data-on-employee-ios-devices-with-google.html

To better protect the G Suite data stored on your employees’ personal iOS devices, you can now specify that certain iOS apps be “managed” if your domain has [advanced mobile device management](https://support.google.com/a/answer/6328699) enabled.


If an app is managed, you can:

- Prevent the app’s data from being backed up to iCloud.
- Block unmanaged apps from opening managed app files.


![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiwttFgHk3KZRvXZZElJVmPqtMWs84CJSv-C3qq-44QQZygl3sLKNyYxW7J8BxwR_0ZnsMYQvH_lzNA8YSc_zjeDkDLr-KEVlES-Thdqcnwo4xokkG_P5haSxs9d6xQfYJ1R6QDS5-499E/s640/Managed+iOS+1.png)


Note that these actions will impact both personal *and* corporate data on managed apps. Visit the Help Center for more information on [how to manage apps on iOS devices](https://support.google.com/a/answer/7679595).


**Designate an app as managed**

When you [whitelist a new app for iOS devices](https://support.google.com/a/answer/7679595), you can now choose to “Make this a managed app.” Once you make the app managed, you can also select to have it automatically removed from a device if that device’s MDM profile is removed.


![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhHuMaF8QiEpE5F2DISce0L-4QZ8yk03ZTBImEEyZITZe5zPHI1eDPi2Nc_qDt6JlAyvpRC5MxD1fWmmZktoNsyqni1HCMe1ud_wdrhz5ptHAdxLwgsFF4KZZ0LZy26Cj0ECfnpUbEC7rY/s640/Managed+iOS+2.png)

*When you whitelist a new app for iOS devices, you can now make it “managed.”*


If you previously whitelisted an app, you can make it managed by [changing that app’s settings in the Admin console](https://support.google.com/a/answer/7679595#settings). 

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhDYOaMmm0vnZvBkJecVmUnBAQOjpF7eqTok5DUOnYjQ-yWWxoqhv4DsqOpvhEHrQjO1sVF15HChyphenhyphen7Zqf3KV89-H2VTxYg0JkdauZmDqrm6JFEjQxFwKfd-TvQ5uHwJitXvjwXnCkVEug8/s640/Managed+iOS+3.png)

*You can make an app you’ve already whitelisted managed by editing the app’s configuration in the Admin console.*


**User notifications and required actions**

If you designate an app as managed, any users with that app downloaded will be prompted to update it in their [Google Device Policy app](https://support.google.com/a/users/answer/3521320).


![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhjSdTSWOhup0DJyijGupfig2LQce4SCSQcHEUu29oPYS0X-NbEvEXFPzSUF7B_auJPnB0IMlqJQ4iczIcIvdiYZZvGq07R5crNrWa2cmTx9Gag1aV2HqbahxE8CbZJj7-JDCk-v2TG7pA/s640/Managed+iOS+4.png)

*Users will be prompted to update apps that are marked as managed by their admins.*  

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiRt1rXbAeUeOGp3Qg46A-IiYg4J4139iPEN9iJrTOu0EdFSwgkYNhbPe8oDWhNlaiIkmSAYYssq7ubwz3ccoRh0syw5I4ODf4w1U4ECRtpi0D6QiXxtpRqhIuQ62XIZ8vAWeXPfVCvmFE/s640/Managed+iOS+5.png)

*Users need to accept management of their apps or they’ll lose access to all corporate data on their phone.*


If a user doesn’t take action within 12 hours of receiving the notification, they’ll receive another notification prompting them to make the required apps managed.


![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiVvU4bhLlo3KJ0q1Ft8DmMIWODkBbq4bZY8yI-_dMBwgozPmCXgyF3Buojh09zvz-jnzSZGXnBzAuMjT5HZcarz97I6FfZaTPaCWlgOKY3k6zVMYUZYLE9-jNum0EAg6vLiSwn7CI7z4E/s640/Managed+iOS+6.png)


If a user doesn’t take action within 24 hours of receiving the notification, they’ll no longer be able to access corporate data *anywhere on their device*.


![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEh_0mp_nf9e6x1LSflhF1u5idB4k8RU7WkpjsKJw6S9lVufrDgd0M_l1vEb93vrhKSPzMR96_fpzdMKM8lgKbFwrFLJlvuVi-MR0WQqZTWBgqmi-JSIl2XacU8bK_HyJy3AMvtNT7YrtmA/s400/Managed+iOS+7.png)


Note that if you make a previously managed app “unmanaged,” users will need to remove the [Google Apps Device Policy Payload Profile](https://support.google.com/a/users/answer/7320208) before the app becomes unmanaged.


**Launch Details**

[*Release track:*](https://support.google.com/a/answer/172177)

Launching to both Rapid Release and Scheduled Release


*Editions:*

Available to all G Suite editions


*Rollout pace:*

Extended rollout (potentially longer than 15 days for feature visibility)


*Impact:*

Admins and end users


*Action:*

Admin action suggested/FYI


**More Information**

[Help Center: Recommend and manage iOS apps](https://support.google.com/a/answer/7679595)



[**Launch release calendar**](https://gsuite.google.com/whatsnew/calendar/)

[**Launch detail categories**](https://gsuiteupdates.googleblog.com/2015/07/google-apps-launch-announcement.html)

[**Get these product update alerts by email**](http://feedburner.google.com/fb/a/mailverify?uri=GoogleAppsUpdates&loc=en_US)

[**Subscribe to the RSS feed of these updates**](http://googleappsupdates.blogspot.com/atom.xml)
