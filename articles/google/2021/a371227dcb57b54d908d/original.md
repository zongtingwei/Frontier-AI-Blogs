# Join Google Meet calls from third-party video conferencing systems more easily

Source: https://workspaceupdates.googleblog.com/2021/03/join-google-meet-calls-from-third-party.html

### What’s changing

We’re making it easier to [join Google Meet calls from third-party video conferencing systems](https://support.google.com/a/answer/7673980). Specifically,

- If you’re using third-party video conferencing hardware with a third-party calendar service, you can now enable your users to join Meet video calls with just one click from the device.
- If you’re using third-party video conferencing hardware with Google Calendar, you can now choose to have SIP meeting codes automatically added to new Calendar events.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEih0mKqTYQ6nnvolJ1pEWjtmuZZzdkPvd7P_Dwh1afpOscVAOaJdkJQqdRRarl2AWZm5ikAvdRVQ1U2pyhoG7ufLmxvhwQZEXVq_J6TJ_FEEVzDxyGscvi_-NT4kIuP_Qa1insumuZdFEw/w640-h520/Join+SIP.png)

### Who’s impacted

Admins and end users

### Why it’s important

Meet supports [SIP URI](https://en.wikipedia.org/wiki/SIP_URI_scheme)—a common way to let video conferencing systems know how to join calls—but to date, many customers have found it difficult to use. With this launch, we’re giving admins the option to automatically add SIP join information to new third-party calendar events—thus making it easier for third-party hardware solutions to find and join Meet calls. If the hardware you use doesn’t have a calendar integration, we’ll automatically add SIP join information to new Calendar events. This should make it easier for users to join Meet calls on third-party video conferencing hardware.

### Getting started

- **Admins**: These features will be off by default. To take advantage of them, you need to download and install Pexip Infinity gateway and turn on Meet interoperability in the Admin console. You must then choose to use long meeting IDs. Visit the Help Center for instructions on [how to use Meet with third-party video conferencing systems.](https://support.google.com/a/answer/7673980)
- **End users**: There is no end user setting for these features. They will only work for users with interop enabled.

### Rollout pace

- This feature is available now for all domains.

### Availability

- Available to Google Workspace Essentials, Business Starter, Business Standard, Business Plus, Enterprise Essentials, Enterprise Standard, Enterprise Plus, Education Fundamentals, and Education Plus, as well as G Suite Basic, Business, and Nonprofits customers. A gateway license from Pexip or a Pexip partner is required for Meet interoperability.
