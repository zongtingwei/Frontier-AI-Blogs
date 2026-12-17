# AI agents in Google Chat now support message streaming and sessions for an improved experience

Source: https://workspaceupdates.googleblog.com/2026/12/ai-agents-in-google-chat-now-support-message-streaming-and-sessions-for-an-improved-experience.html

With enhancements to the Google Chat API, developers can now build AI agents in Google Chat using real-time message streaming and conversation sessions to provide responsive, multi-turn agent experiences across web, Android, and iOS.

**Organize conversations into sessions**

Turning on Agentic features in the Google Cloud console adds an Agent label to your Chat app and moves your app to the Agents Section. It will also organize 1:1 direct messages into separate sessions.

- **Multi-turn task threads:** You can start a fresh session for a new topic and revisit past threads from the Recent list
- **Session management APIs:** Agents can start sessions, list threads, and update session titles and icons through the Google Chat API.

| ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEiiaJPvWFRaOwHTA2jh0VNCeeaZybQfnwMEf9dOTbJLIDGo-nfbGw3-DSwgJclErvI27LqSfEU9iHUnTMbH61FD4ocXzNt5YYxAILTK640sPqtcZjBnaYIeXNDwiUf7D6_bS5urYd7i7GBjO-CLli7nWWL9mYO4vxzhCY_ud01Q5AXJS4_ml5ZOhJz8jxI/s1600/AI%20agents%20in%20Google%20Chat%20now%20support%20message%20streaming%20and%20sessions%20for%20an%20improved%20experience%20-%207293%20-%207294%20-%201.png) | 
| *Opt into Agentic features in the Google Cloud console*   | 

| ![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEhE4tT1sGLDMgLLEXbB8m8YkCrB9xQz-2MSd3fHUvqs6vPWXy_XHObfLC90FUac2xHbIamuRnZ6t2JWA617nu9W7ywah11J33OUXW00I_phsCaspwn_doqkz0DyXJusrLpS4_dBqo5DcEZIeXjvvvGPUELdNVuFmMbbi5BPwqjBJvjBYUpRvGFHElRzOv4/s1600/AI%20agents%20in%20Google%20Chat%20now%20support%20message%20streaming%20and%20sessions%20for%20an%20improved%20experience%20-%207293%20-%207294%20-%202.png) | 
| *Organize conversation into sessions* | 

**Stream real-time progress and responses**

With message streaming, you can follow an agent's progress in 1:1 direct messages, group DMs, and spaces:

- **Live progress and steps:** Show a real-time status label (such as "Thinking…" or "Searching documentation…") with a list of intermediate steps.
- **Incremental text responses:** You can view textual responses as they are generated instead of waiting for the entire response to be generated
- **User-initiated cancellation:** Let the user select Stop at any time so the agent can save the partial reply or discard it.

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEgy15gTtfexFaw4CidEDn3D6A0pnFXUCum3M92Vp2YbRziYZ-QsJZ25QLN9W3uCagVjbJQPK_w2vH1l-aqTSSzbJM0DOZIzENb9jJsGRnWwnP_azWc9cWTC8Lepm1CBiyaZYvy8yxV2C3nPmTwKy9FAzzVqgh-k9uiVPVFB0K3sz5SpgE1JrbC9ELTlGWw/s1600/AI%20agents%20in%20Google%20Chat%20now%20support%20message%20streaming%20and%20sessions%20for%20an%20improved%20experience%20-%207293%20-%207294%20-%203.gif)

### Getting started

- **Admins:** There is no admin control for these features.
- **End users:** There is no end-user setting for these features. Message streaming and sessions appear in Google Chat apps whose developers have enabled them. Users on older Android or iOS app versions should update Google Chat to view live streaming responses.
- **Developers:** Turn on Agentic features on the Google Chat API Configuration page in the Google Cloud console to enable sessions, and use the Google Chat API to stream messages and manage session threads. Visit the Google Chat API documentation to [learn more about streaming messages](https://developers.google.com/workspace/chat/stream-messages) and [organizing conversations into sessions](https://developers.google.com/workspace/chat/sessions).

### Rollout pace

- [Rapid Release and Scheduled Release domains:](https://support.google.com/a/answer/172177) Available now

### Availability

- Available to all Google Workspace customers, Workspace Individual subscribers, and users with personal Google accounts

### Resources

- Google Chat API Developers: [Stream messages using the Google Chat API](https://developers.google.com/workspace/chat/stream-messages)
- Google Chat API Developers: [Organize conversations into sessions](https://developers.google.com/workspace/chat/sessions)
