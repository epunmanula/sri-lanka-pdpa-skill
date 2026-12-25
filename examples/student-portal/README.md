# Student portal case study (fictional)
A student portal stores one account ID, a batch ID, optional contact details and course registrations; access student rosters through a scoped backend, not a public list.

| Activity | Privacy control |
|---|---|
| Register | Minimize identity fields, verify purpose, use server-side validated registration |
| View schedule | Share only required batch information |
| Coursework | Enforce batch and group membership; limit leader editing |
| Account recovery | No plaintext password or full email in logs |
| Unlink / delete | Review dependent records, legitimate retention, cached files and integrations |

Synthetic tests: two student batches, staff vs student, restricted file download, account suspended on another device, export and deletion. Document processing grounds, age/child assessment, recipients and retention rather than assuming all processing is consent-based. No real student data included.
