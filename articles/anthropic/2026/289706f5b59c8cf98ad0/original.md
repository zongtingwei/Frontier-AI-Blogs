# Compliance teams can now get transcripts of Cowork sessions started on web or mobile

Source: https://claude.com/changelog/compliance-api-cowork-cloud-sessions

Cowork sessions that start on claude.ai web or mobile are now available through the Compliance API, so you can include them in your audit process. Claude Enterprise organizations can retrieve the transcripts, in beta.

`GET /v1/compliance/apps/sessions/remote` lists sessions, and `GET /v1/compliance/apps/sessions/remote/{session_id}/messages` returns one transcript. The [Compliance Access Key](https://claude.ai/admin-settings/api-access) you already have works, with the `read:compliance_user_data` scope.
