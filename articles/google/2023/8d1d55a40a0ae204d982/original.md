# Upcoming changes to third-party cookie requirements in Google Drive

Source: https://workspaceupdates.googleblog.com/2023/10/upcoming-changes-to-third-party-cookies-in-google-drive.html

### What’s changing

[Google Chrome and other browsers have begun phasing out third-party cookies](https://developer.chrome.com/en/docs/privacy-sandbox/third-party-cookie-phase-out/)in order to better protect user privacy. Starting January 2, 2024, Drive will start serving downloads without requiring third-party cookies that are embedded on third-party websites. This is separate from downloading files from Drive.

If you have specific workflows in place that rely on Drive’s download URLs or use an app which relies on Drive’s download URLs, you’ll need to switch to the [Drive and Docs](https://support.google.com/docs/answer/183965?hl=en&co=GENIE.Platform%3DDesktop) publishing flows by January 2, 2024. Specific instructions are below.

### Who’s impacted

Admins, end users and developers

### Why it’s important

Serving downloads without requiring third-party cookies will work to improve usability, security, and privacy for Drive users.

### Additional details

Learn more about how to audit your code to look for third-party cookies and what action you can take to ensure you're all set for the end of third-party cookies [here](https://developer.chrome.com/en/docs/privacy-sandbox/third-party-cookie-phase-out/).

### Getting started

- **Admins:** There is no admin control for this feature.
- **End users and developers:**
- Use an iframe (HTML element that loads another HTML page within the document) on your website to load the content. You can do this by going to the file in Drive and taking the next relevant step:
- For Workspace files (Google Docs, Sheets, Slides, and Forms file types) use the [Google Docs publishing URL](https://support.google.com/docs/answer/183965?hl=en&co=GENIE.Platform%3DDesktop) of the file.
- For other files, once opened in Drive, select “Open in new window” from the overflow menu, and then open the overflow menu and select “Embed item…”, which provides the iframe HTML tag.

### Rollout pace

- Switch to the [Drive and Docs publishing flows](https://support.google.com/docs/answer/183965?hl=en&co=GENIE.Platform%3DDesktop) by January 2, 2024

### Availability

- This impacts all Google Workspace customers and users with personal Google Accounts
