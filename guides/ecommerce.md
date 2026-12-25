# E-commerce and ticketing
- Collect delivery, billing and attendee data necessary for specific purposes; avoid full NIC/passport collection unless a documented need and appropriate ground exists.
- Prefer a payment provider's hosted/tokenized checkout; avoid storing payment credentials. Restrict invoice, order and bank-slip access by account/role.
- Use random opaque ticket IDs in QR payloads, not names or identity numbers. Server-side validation, bounded lifetime/replay controls and gate permissions should be reviewed.
- Separate operational messages from optional marketing and document applicable requirements. Prevent public attendee exports and cross-organizer access.
- Document accounting retention, refunds and disputes; do not delete legally necessary transaction records blindly.
