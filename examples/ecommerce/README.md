# E-commerce / ticketing example (fictional)
Use opaque random ticket identifiers; the QR code must not include the attendee's name, email or identity number. Gate staff see minimum validation data. Revalidate server-side with bounded expiry and replay controls. Store any necessary receipts privately and only expose to authorized users with appropriate access. Delegate payment collection to a vetted provider where possible.

Test that organizer A cannot retrieve organizer B's attendees, a revoked scanner cannot validate, exported tickets are scoped, and refund/account-erasure workflows preserve justified financial records. Record payment provider and transfer responsibilities; request identity data only with a documented need.
