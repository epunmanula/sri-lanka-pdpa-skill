# AI and speech applications
- Map prompts, uploaded files, transcripts, embeddings, voice and identifiers through client, server, model provider, logs and storage. Minimize or redact before sending to external models.
- Inform the user about external processing and optional features; prefer local/offline alternatives where workable. Verify microphone/speech service behavior, not only UI permission.
- Keep API keys server-side; use separate project keys, scoped API access, rate limits and abuse controls.
- Prevent prompt injection from accessing unrelated accounts, private documents or privileged actions. Use retrieval authorization at query time, not only a model instruction.
- Check training/retention settings, regions, subprocessors, deletion of chat/embeddings, and transfer instrument. Do not promise no retention unless verified contract/configuration supports it.
- Assess profiling and automated decisions, DPIA and human review where applicable. Use fictional evaluation prompts.
