# Browser extensions
- Request smallest practical host and API permissions, preferably user-initiated activeTab or narrow host patterns. Explain what is read and why.
- Do not collect unrelated page content, background messages, browsing history or third-party identifiers when unnecessary. Own-account exports still may contain other people’s personal data.
- Treat content scripts and messages as untrusted; validate senders, origin and message schemas. Never embed privileged API secrets.
- Keep data local where practicable, protect exports, and provide clear deletion. If sync/upload is offered, disclose recipients and retention before transfer.
- Review store disclosure requirements and actual network requests with synthetic or own authorized test data. Public profile visibility is not a blanket lawful ground for bulk scraping.
