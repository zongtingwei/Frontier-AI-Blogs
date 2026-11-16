# Format change for secondary Calendar and resource calendar IDs

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2020.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2020-05-20

The blog announced that starting June 3, 2020, calendar IDs for newly created secondary calendars and resources would use a new format that no longer includes the G Suite account domain name. Resource calendar IDs changed from {domain}_{random characters}@resource.calendar.google.com to {random characters}@resource.calendar.google.com, and secondary calendars similarly dropped the domain before @group.calendar.google.com.

## Practical use

Alerts developers or admins who maintain scripts that parse or extract domain names from resource or secondary calendar IDs to update their scripts; the change is purely cosmetic and affects no Calendar functionality.

## Evidence and limitations

The change rolled out on Rapid and Scheduled Release domains as an extended rollout (potentially longer than 15 days) starting June 3, 2020, and applies only to newly created calendars; existing calendar IDs are unchanged.

[Source](https://workspaceupdates.googleblog.com/2020/05/change-to-format-of-secondary-calendar.html)
