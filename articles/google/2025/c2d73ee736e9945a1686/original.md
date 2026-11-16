# Build and deploy a single app across Chat, Gmail, Calendar, Drive and more with the Workspace add-ons framework

Source: https://workspaceupdates.googleblog.com/2025/07/build-and-deploy-single-app-across-chat.html

### What’s changing

Previously available as part of the [Google Workspace Developer Preview Program](https://developers.google.com/workspace/preview), we're excited to announce that the ability for developers to build Google Chat apps using the Workspace add-on framework is now generally available.

The [Workspace add-ons framework](https://developers.google.com/workspace/add-ons) makes it possible to build and maintain one app that works across multiple Workspace apps including Gmail, Calendar, Drive, and Chat. This reduces complexity and improves the experience for developers, system admins, and end-users.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgwhcmOzttHfsbMVkEcnQpmzRo8tZA66E2Qs4sizqoOAsv01h4QzJTRKfWtAnbGG1OxgXoNFhmvLcc-tmqQyHG109ox9eXETiGRfCF0pLFJMMkRzUzrCyy9hTGMiL1TOopXRid5azGJQ2c1cT-GdaucRPHGrrfbzTeEnR-bdVNn28pQ4LVCQC7pMpGcttw/s16000/unnamed.gif)

In Chat, Workspace add-ons can provide helpful features, such as:

- Previewing links from Chat messages and taking action without leaving the conversation.
- Automating tasks across Google Workspace applications.
- Receiving alerts or notifications from linked external services.
- Combining external data from 3rd party apps and services with your data from Gmail, Chat, and Calendar.

![Chat app interacting with Calendar and Gmail data](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEjGX-7q_R7o9ekiCduo7g6l-eFwUVhVAZoVPbwAF2_-zlxW3XFTToYeHK6bM7eQyKzurR5PVYHaBVkchD1M1GAliFuLBFsOu50zXZ6h7h73N4AI1Q18d04bwB_DA8-gbTidPRCdQRE7xWINXZEHP8cxtq6ArfVw4MmArHm25fE1rRyqXezhomwP4iK2pfI/s16000/unnamed1-ezgif.com-crop.gif)

### Additional details

Lucid, developers of [Lucidchart](https://workspace.google.com/marketplace/app/lucidchart/7081045131), [Lucidspark](https://workspace.google.com/marketplace/app/lucidspark/447378736656), and [Lucidscale](https://workspace.google.com/marketplace/app/lucidscale/81661568882?flow_type=2&e=48754805), recently updated their existing Workspace Add-ons to now support Chat. These integrations with Google Chat enable link previews, quick search, and access management all within Chat.

See more details on the Lucidchart, Lucidspark, and Lucidscale integrations [here](http://workspaceupdates.googleblog.com/2025/07/lucidchart-and-lucidspark-google-chat-apps.html).

Soon, other partners, including Asana, Confluence, Figma, HubSpot, Miro, Polly, ServiceNow, Trello, 1Password, and more will be releasing Chat apps built on the Workspace add-ons framework.

![](<https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhF_6OZRhDoIBCguH5dgdUO2xC9v9OgNRVorbWhBCZo1W7riQNLAbL2MvRhPEXi5wXQa4UtkQHzHkFWataE9Y8TXEka79Wb7r9qqGVq9Hz5r9EigloOXIYNsdcOxP5TOaF06aUTf_Lf8_ObFfSx1J9Pqs_xm38MQMtrKpAO4XJJybGfnYJs-yeEkteIHxI/s16000/unnamed%20(13).png>)

Upcoming ServiceNow integration with Chat

![](<https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEi-e7sw17DOjRmfJU2vI-2FFU1IK0rcyDqEY9uJRWH1VmhqRlcDczISYCir8W_Lh0INhk7VYnd-Zey5lGqUPhRh5bbCXGB5-sLd3YHKo7J1UUntHU9LJRfuOlAPFh6E8tnJ8jLEueF-QQ6ORxwQ_YCMnAZV2cfZWSHPaX1jfkmEs9V30pk_E058lKJQ7UE/s16000/unnamed%20(14).png>)

Upcoming Figma integration with Chat

![](<https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhXvJdhyphenhyphenYpqueBkhuRkqTtdnYz8UL-N_OYWnYY5Gy4CwC5rfkolUStdEt-fTIrC19254RsXVRS0PxKcZZGD3v0SWo2Ou-88WKLGga3oVK8SghvIxAH5m1tXanH_CRIk92wjFNK9XirWeLpanAx9s45nqSrS9X6J96cErxP19pruf_wPdJoEeTWZMenf5gg/s16000/unnamed%20(2).gif>)

Upcoming Miro integration with Chat

### Getting started

- **Developers**: Visit the developer documentation to learn how [Google Workspace add-ons work in Chat](https://developers.google.com/workspace/add-ons/chat) and other information to get started.
- Apps Script developers can quickly build a Chat app as a Workspace Add-on using the [Quickstart Guide](https://developers.google.com/workspace/add-ons/chat/quickstart-apps-script), or using the [Apps Script Chat app template](https://script.google.com/corp/home/projects/create?template=chat).
- Apps Script developers can also refer to this Youtube tutorial published by our Workspace Developer Relations team: [Build a Chat app as a Google Workspace add-on with Apps Script](https://www.youtube.com/watch?v=pDthZ2xssDc). This details how to build a Chat app as a Google Workspace add-on with Apps Script and extend it to other Workspace applications (Calendar, Gmail, Drive, Docs, Sheets, and Slides). Source code links are available in the description as well.
- Developers that would like to build a Chat app as a Workspace Add-on using HTTP services can follow this [Quickstart Guide](https://developers.google.com/workspace/add-ons/chat/quickstart-http).
- Our Google Workspace Developers YouTube channel has also published a video showing how a Chat app can configure Calendar events, and Gmail vacation responder settings: [Build a Chat app as a Google Workspace add-on with Apps Script](https://www.youtube.com/watch?v=pDthZ2xssDc).
- **Admins**:
- Admins can choose to admin-install Chat apps for their users, so that the Chat app will automatically be available for end users.
- If admins allow users to install Chat apps from the [Workspace Marketplace](https://workspace.google.com/marketplace?host=chat), end users can browse the Marketplace to discover and find Chat apps to install.
- Visit the Help Center to learn more about [Getting started as a Marketplace app admin](https://support.google.com/a/answer/14009805).
- **End users**:
- Install Chat apps from the [Workspace Marketplace](https://workspace.google.com/marketplace?host=chat).
- Visit the Help Center to learn more about [Using apps in Google Chat](https://support.google.com/chat/answer/7655820).

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Available now.

### Availability

- Chat apps are available to all Google Workspace customers, Workspace Individual Subscribers, and users with personal Google accounts
- Developing Chat apps is available to all Google Workspace customers
