# Project tracker

The selected stack is Python, Django, SQLite, and server-rendered templates.

The authenticator owns account creation, login, logout, session persistence, and the authentication guard for to-do routes.

| Requirement | Status |
| --- | --- |
| Email and password sign-up | Implemented |
| Login and logout | Implemented |
| Sessions survive refresh and expire after seven days | Implemented |
| Signed-out visitors are redirected from list routes | Implemented |
| Empty fields, duplicate emails, and incorrect credentials show errors | Implemented |
| List and item CRUD with per-user ownership checks | Pending |
| Public HTTPS deployment | Render Starter Blueprint prepared. Provisioning and live verification pending. |
| Judge account with sample data | Pending list and item integration. |

While integrating list and item routes, use the authenticated user ID in every database read and write. Verify the public HTTPS flow and cross-account isolation before submission.
