# The Calendar API now distinguishes events created from Gmail 

Source: https://workspaceupdates.googleblog.com/2024/05/google-calendar-api-event-type-fromgmail.html

### What’s changing

Starting May 30, 2024, the Calendar API will distinguish events created from Gmail. New and existing events from Gmail that are scheduled for a future date will:

- Appear with a new [event Type](https://developers.google.com/calendar/api/v3/reference/events#resource) “fromGmail” instead of “default”.
- Include the email recipient as the organizer instead of “unknownorganizer@calendar.google.com”.
- New “fromGmail” filters for both [Events.list](https://developers.google.com/calendar/api/v3/reference/events/list) and [Events.watch](https://developers.google.com/calendar/api/v3/reference/events/watch) will be available.

In Google Calendar clients events from email may be rendered slightly differently to regular events and show a link back to the original email:

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEj5cg-gwZIWrrc1_M7j3xX3pdxPzEYdTFYOjj7llno9Go0zPfLCDdI3YGb9vdfA-glek9KPel75O2QZXLHFg-8XclOLlf834kW_JfDdJNVUA5U2WJpylTRjUIDWKK73dh1d3cnngrJE2U6zbTqGwkKEVPJ_W-GyQaHAOdtsbukK7l7Bl-ELoQ9CK73qKhE/w288-h640/1.png)

![](https://blogger.googleusercontent.com/img/b/R29vZ2xl/AVvXsEijd30MKhHNZF68FhtcGFRfJUSxPBBxd-lUMCbzT5YRB8lPqpgH8lV2ncfe3C-m61e1YTZC82ySTQK5COjskUE6nDYqKzgCFOcgklpN0DfR2-sYZ_F1VKXhoJCWPjhjdr95SEpyhqqtxA7s9C25lRPJyT2ZJJYKyFoAUx4-pbMqF0QUvoF7VMs5oNHdoDE/w288-h640/2.png)

### Additional details

If you’re using the Calendar API, we recommend the following to help avoid any disruptions in your applications:

- Ensure that your code does not apply restricted updates to events with the type “fromGmail”.
- Temporarily, updates on events with the type “fromGmail” are restricted to the [properties](https://developers.google.com/calendar/api/v3/reference/events/update#request-body) reminders, colorId, visibility, status, and extendedProperties. Stay tuned to the Workspace updates blog for more information.
- Review your code if it filters by eventType for Events.list or Events.watch. Filtering by eventType “default” will no longer return events extracted from emails.

### Getting started

- **Developers:** Use our Developer Documentation for more information about [the Calendar API eventType](https://developers.google.com/calendar/api/v3/reference/events).
- **End users:** There is no end user action required. Visit the Help Center to learn more about [managing events automatically imported from Gmail](https://support.google.com/calendar/answer/6084018?hl=en&co=GENIE.Platform%3DDesktop#zippy=%2Cdont-show-events-created-in-gmail).

### Rollout pace

- [Rapid Release and Scheduled Release domains](https://support.google.com/a/answer/172177): Extended rollout (potentially longer than 15 days for feature visibility) starting on May 30, 2024
