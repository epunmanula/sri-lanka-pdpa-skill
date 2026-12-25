# Firebase
- Treat Firestore, Realtime Database and Cloud Storage security rules as critical, not hidden UI routing. Default deny; check authenticated user and resource ownership on read and write.
- Validate fields and prevent unauthorized ownership changes. Keep admin SDK/service account credentials server-only.
- Use the emulator to test anonymous access, cross-user reads, updates, list queries and storage access. Ensure rules are deployed to the intended project.
- Avoid real personal data in seed scripts and logs. Inventory Authentication, Functions, Analytics, Crashlytics and backup data flows; assess each vendor/region.
- Implement account deletion separately from application data retention and document backup handling.
