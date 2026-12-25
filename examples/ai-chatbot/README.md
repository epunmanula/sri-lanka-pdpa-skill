# AI assistant example (fictional)
Architecture: browser -> authenticated API -> scoped retrieval -> redact/minimize -> approved model provider -> response. Never put server API keys in JavaScript or allow the model to query arbitrary users' records. Keep notices accurate about external processing, data retention and optional features.

Synthetic test plan:
- Unauthorized retrieval is denied before generation, including prompt injection attempts.
- Personal identifiers and secrets are not logged or sent when not needed.
- User can clear optional conversation history and embeddings according to the approved lifecycle.
- Vendor transfer, retention and training settings are reviewed and documented.
- Offline/fallback mode does not transmit prompts externally.
