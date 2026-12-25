# Mobile apps
- Ask for microphone, camera, location or contacts only when necessary, with just-in-time explanation. Minimize background collection and avoid blanket permission.
- Store secrets in platform secure storage; do not rely on ordinary preferences for sensitive content. Encrypt sensitive offline records with appropriate key management.
- Clear account-specific caches at logout/account switch; avoid sensitive push-notification previews, screenshots in logs, and real crash payloads.
- Check cloud sync, app SDKs, analytics and backup settings; reconcile actual store privacy disclosures with app behavior.
- Provide access/deletion workflows; handle offline queues and conflicts without restoring erased data unexpectedly. Test on shared devices and lost-network scenarios.
