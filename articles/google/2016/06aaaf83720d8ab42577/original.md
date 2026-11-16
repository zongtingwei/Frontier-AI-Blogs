# Your emails, optimized for every screen with responsive design

Source: https://workspaceupdates.googleblog.com/2016/09/emails-optimized-for-every-screen.html

*(Cross posted from the[Apps Developer Blog](http://googleappsdeveloper.blogspot.com/2016/09/your-emails-optimized-for-every-screen-with-responsive-design.html))*


*Posted by[Pierce Vollucci](http://plus.google.com/+PierceVollucci), Associate Product Manager, Gmail and [Steve Bazyl](https://plus.google.com/+StevenBazyl), Developer Programs Engineer, Google Apps*

When you send emails, your recipients might read them on a computer, tablet, or phone—or more likely, all three. However your message might look different on all these devices. Later this month, you’ll be able to use CSS media queries with Gmail and Inbox by Gmail to ensure that your message is formatted the way you intended, whether it's viewed on a computer, a phone in portrait mode, or a tablet in landscape mode. You’ll be able to change styles based on width, rotation, and resolution, allowing for more responsive formatting to optimize your email for every device.

| ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj5bVqvdy7Ifw9FWxHnf_bGZ1SuqDaLEANy3fsq0dtSfZdieVwLII6GA3MXJqq072se-kToZnA0fBOUMRUnIX-XaIDimBs22ns2YqwKEXrzJHCRn4MFDj9UiXvIMV1uIt87gJYsEowkDbc/s640/responsive+design+email.gif) Example of an email before and after responsive design | 

In discussions with email designers, these supported CSS rules were identified as the most useful media queries to support responsive design. This is just one part of an overall effort to expand CSS support in Gmail and to give email designers more control over how their messages are rendered. For example, the CSS below applies the color red when the screen width exceeds 500px. 

```
@media screen and (min-width: 500px) {
  .colored {
    color:red;
  }
}
```
You can find the full list of supported CSS rules in the [developer documentation](https://developers.google.com/gmail/design/css). We hope this reference helps you create more feature-rich, responsive email for users. Happy formatting! 



**Launch Details** 

*Release track:* 

Launching to both Rapid release and Scheduled release after September 29, 2016


*Rollout pace:* 

Gradual rollout (more than 3 days for feature visibility) 


*Impact:* 

All end-users


*Action:* 

Change management suggested 


**More Information**[Gmail Blog](http://googleappsdeveloper.blogspot.com/2016/09/your-emails-optimized-for-every-screen-with-responsive-design.html) (for end-users)
*Note: all launches are applicable to all Google Apps editions unless otherwise noted*


[**Launch release calendar**](https://apps.google.com/whatsnew/calendar/)

[**Launch detail categories**](http://googleappsupdates.blogspot.com/2015/07/google-apps-launch-announcement.html)

[**Get these product update alerts by email**](http://feedburner.google.com/fb/a/mailverify?uri=GoogleAppsUpdates&loc=en_US)

[**Subscribe to the RSS feed of these updates**](http://googleappsupdates.blogspot.com/atom.xml)
