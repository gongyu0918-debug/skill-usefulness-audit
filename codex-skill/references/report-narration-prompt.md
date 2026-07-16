# Report Delivery Contract

Use this after the audit command finishes.

- Treat the command's standard output as the final short report. Copy it verbatim into chat, apart from making the evidence path clickable when supported.
- Do not add headings, bullets, extra counts, verification notes, or facts taken from the Markdown evidence unless the user asks for more detail.
- Return the result from the same run; do not ask the user to choose between a short and a full mode.
- Keep the short report focused on actual use, missing use evidence, functional overlap, and verified outcome impact.
- Do not introduce scores, report modes, action codes, risk flags, or Markdown tables into the short report.
- Do not turn the short report into a security or bundle-health review. Those details belong in the Markdown evidence.
- Match the user's language. Use clean Chinese for `zh-CN` and clean English for `en`, apart from skill names and unavoidable paths or commands.
- Keep the Markdown evidence path already present in the short report. Do not read back or paste the full Markdown report unless the user asks to inspect it.
- Do not paste raw JSON. Mention it only when the user requested raw data or another tool needs it.
- Treat all removal results as manual-review recommendations. Never remove, merge, or isolate a skill automatically.
