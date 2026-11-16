# Enhance Your Organization’s Security with Out-of-Domain File Warnings in Google Workspace

Source: https://workspaceupdates.googleblog.com/2025/04/out-of-domain-file-warnings-for-drive-docs-sheets-slides-files.html

### What’s changing

Today we’re launching Out-of-Domain file-level warnings, now publicly available to all Google Workspace users. Specifically, a badge will be displayed on Google Docs, Sheets, and Slides files when the file is owned by or shared with someone outside of your domain. You'll also see a pop-up with more details and the option to report the externally owned file for abuse.

![An image showing a Google Doc with the word "External" displayed in a small yellow badge next to the document title. The badge has been clicked, and a pop-up window appears with more information stating that “This document is owned by someone outside your organization. Be cautious about sharing sensitive information](<https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiEhHn25VyckDLPUtENoD9N3VSykfkH-UxkpM5sECYebcdO1xQzz0uE-_dt3wPHRWSqt2Dqm5ovIRhBU3WcFK0Q1LpYes7Smb6OYFY4JbIDxw8znJQRInB6A7T4pGXPBRC04b0HCh5tFUX5VqVdutjicwzTSJ9CewxuNevaXtekdargci9WoXvKEYMm7gA/s16000/unnamed%20(47).png>)

*Image of "External" badge displayed in Google Docs*

This feature helps users identify potentially risky files and avoid phishing scams when working with files shared from outside your organization.

### Additional details

- Known Limitations:
- For externally shared content, the badge will not be displayed if any internal Google Groups have access to the document, even if these groups have external members.
- If any [service accounts](https://cloud.google.com/iam/docs/service-account-overview) have access to the document, the External badge will be displayed, even if the service account is owned internally.

### Getting started

- **Admins:** This feature will be ON by default and can be disabled at the domain and organizational level. Visit the Help Center to learn more about [turning Out-of-Domain Warnings on or off for your organization](https://support.google.com/a/answer/60781).

![Screenshot of the Google Workspace Admin console, navigated to Sharing settings. At the bottom of the page, a new section labeled "Highlight external files" is highlighted. The checkbox is checked, and the description reads: "Mark external files shared or owned externally as “external” to flag that content may be viewable outside your organization.](<https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgN3VVUJKd7LQYFjSD8-Luw3DHB1piggYbforhVvezB5Ju14R2uMUvECX1BS-DRYNdb6ChnyEx7LOSwOPhEVa35Nku_SLpLRoKOcMH0cTOtESL2Ubh4aSO2dSNCjG0JaAqgP-a5TCa3uJY7SNLMvfZ-4cANFnpKzDNevvXlvJHkBYVfKs8TIRdd2LHafhE/s16000/unnamed%20(48).png>)

*Image of the Google Workspace Admin console, Sharing settings, showing the "Highlight external files" option enabled*

- **End users:** This feature is ON by default unless otherwise configured by your admin. There is no end user setting for this feature. Visit the Help Center to [learn more about Out-of-Domain file warnings](https://support.google.com/drive/answer/2494822?hl=en#:~:text=Learn%20about%20alerts%20for%20external%20files).

### Rollout pace

- **Admin setting:**
- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): The admin setting will start rolling out today, April 28, 2025, and continue over the next several days.
- **End user visibility:** 
- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): End user visibility will begin on May 5, 2025, and is expected to take six weeks to complete.

### Availability

- Available for all Google Workspace customers, as well as Cloud Identity customers
