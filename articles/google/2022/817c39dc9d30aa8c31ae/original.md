#  VirusTotal integration with the security investigation tool provides deeper insight into Chrome events

Source: https://workspaceupdates.googleblog.com/2022/06/blog-post.html

### What’s changing

You can now use VirusTotal to view deeper insights on [Chrome log events](https://support.google.com/a/answer/11236991) in the Security Investigation Tool. This ability is already available for [Gmail event logs](http://workspaceupdates.googleblog.com/2021/10/virustotal-security-investigation-tool-integration.html).

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjKN5PNbqXv56rf_X5Ms2sGROsHS_xiRGHIM3QTlnAoeTCXeoo03-EDTNnfUd5HASW61FpnDWDfAu07wVa2-Ltg9Qzo-mRqeOftUUSfOzGzk9NaMbiTjByo_RrLX7cwi2BgSqQWrkmHZyCkBx74pTe6iRLv7i5cvGM3iL_Yz3qRr0FlGpoUd2r1Lee2/s16000/4jpkav5jeRXBsaf.png)

### Who’s impacted

Admins

### Why it’s important

Admins can use the VirusTotal integration to view more information on Chrome log events, specifically to determine whether any content transfers via Chrome are malicious.

### Additional details

VirusTotal provides an investigation layer on top of alerts but isn’t being used directly for detection or alerting.

Data (file attachment hashes) is only shared to VirusTotal after the admin selects to view the VirusTotal report. **No data is otherwise shared.** 


VirusTotal data is shared with the broader security community. This enables security vendors to collaborate with each other, share important details, and take action to fight security threats.

The VirusTotal report has two versions: Standard and Enhanced. The Standard version is displayed for admins who have the *Security Center > VirusTotal > View report privilege*, and who have one of the required Google Workspace editions. The Enhanced version is automatically displayed for paid VirusTotal subscribers who have an active virustotal.com login session with their VT Enterprise user account. [Visit the Help Center for more information.](https://support.google.com/a/answer/11236991) 

### Getting started

- **Admins:** VirusTotal reports are available to administrators who have access to the security investigation tool. Visit the Help Center to learn more about [using VirusTotal reports in the security investigation tool for both Chrome log events and Gmail log events](https://support.google.com/a/answer/11236991).
- **End users:** There is no end user impact.

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Available now.

### Availability

- Available to Google Workspace Enterprise Plus, Education Standard, and Education Plus customers
- Not available to Google Workspace Essentials, Business Starter, Business Standard, Business Plus, Enterprise Essentials, Enterprise Standard, Education Fundamentals, Frontline, and Nonprofits, as well as G Suite Basic and Business customers

### Resources

- [Google Workspace Admin Help: View VirusTotal reports from the investigation tool](https://support.google.com/a/answer/11236991)
- [Google Workspace Admin Help: Chrome log events](https://support.google.com/a/answer/9393909) 
- [Google Workspace Updates Blog: VirusTotal integration with the security investigation tool provides deeper insight into Gmail events](http://workspaceupdates.googleblog.com/2021/10/virustotal-security-investigation-tool-integration.html) 
- [Google Workspace Updates Blog: Alert Center enrichment with VirusTotal threat context now generally available](https://workspaceupdates.googleblog.com/2021/07/virustotal-alert-center-integration-generally-available.html)
