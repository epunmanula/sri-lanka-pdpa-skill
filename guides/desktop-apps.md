# Desktop / Electron
- Store sensitive local data in a bounded per-user directory with appropriate permissions and encryption/key management where needed.
- Use context isolation and sandboxing; avoid enabling Node.js APIs in untrusted renderers. Validate IPC messages and enforce authorization in the privileged process.
- Scope file access, downloads and protocol handlers; protect tokens with platform secure storage. Avoid logs containing customer data.
- Document offline caches, backup locations, exports and uninstall/logout behavior. Provide clear wipe controls where appropriate without deleting necessary records without authorization.
- Verify auto-update sources and integrity; review remote sync and external analytics.
