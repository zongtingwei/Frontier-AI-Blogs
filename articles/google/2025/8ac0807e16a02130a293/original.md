# A new web address for Google Chat

Source: https://workspaceupdates.googleblog.com/2025/12/a-new-web-address-for-google-chat.html

\[Update: February 11, 2026\] We've encountered unexpected delays in this rollout. Please see the updated timeline below; we'll share more specific dates as they become available.

### What’s happening

We’re launching a faster, more reliable Google Chat experience for web users. Chat will now be served from [chat.google.com](http://chat.google.com) instead of [mail.google.com/chat](http://mail.google.com/chat). Users, however, can continue to use existing [mail.google.com/chat](http://mail.google.com/chat) bookmarks and links. This change will reduce loading time when opening the app and does not change the Chat user interface.

### Getting started

- **Admins and developers:** If you've created an extension that works with Chat, you'll need to make sure it's compatible with the new chat.google.com web address. Please update your extension to ensure it can find and interact with Chat in its new home.
- **End users:** If you’re using Chrome extensions to enhance Chat, they may need to be updated by their creators to function correctly after the move to chat.google.com. If you notice an extension isn't working as expected, check if an update is available on the Chrome Web Store.
- **Admins:** If you've blocked Chat access for your org users using allowlist or block URLs in Chrome (or other browsers), then you will need to add the chat.google.com domain as well. If you've configured website-specific policies for permissions and behaviors (such as allowing or denying access to camera, microphone, notifications, etc.) for Chat, you will need to update these policies to include chat.google.com. Finally, if you've force installed the Chat desktop app (aka Chat PWA) for your organization through a force-install list, you will need to include chat.google.com in this list. Note that blocking chat.google.com will break your ability to use Chat within Gmail and Google Meet.

### Rollout pace

- [Rapid Release domains](https://support.google.com/a/answer/172177): Extended rollout (potentially longer than 15 days for feature visibility) starting on December 11, 2025
- [Scheduled Release domains](https://support.google.com/a/answer/172177): Gradual rollout (up to 15 days for feature visibility) starting in late February, 2026 (we'll update this post when a more specific timeline is available)

### Availability

- Impacts all Google Workspace customers and users with personal Google accounts
