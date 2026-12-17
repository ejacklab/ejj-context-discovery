# Frozen discovery comparison · v0.1

Base `138a86c592c372d8eee3f8ec5a6de4ede773adf6`. Freeze [ten synthetic cases](cases.json), the [answer key](key.json) and this protocol by hash and Git commit before writing either skill file. All prompts and source names are fictitious. No other project data is in scope.

## Run

Use fresh Codex assignments without inherited conversation, one per arm per block (T01–T05 and T06–T10). Do not reveal keys, other agents' work or scores. Within a block, send cases individually in order, retaining only the same skill context across tasks as a user would in a session. No feedback between cases. Isolation is by assignment on a shared machine. Record departures from this protocol.

- A uses native reasoning with the common discovery task only.
- B uses the execution instructions with just the concept-loading line removed.
- C explicitly uses the complete skill. Make the reference available separately. Count a load only if the content is actually returned. Record repeat loads. Measure platform registration and optional prompt-based selection separately from assigned use.

For every arm, provide the exact request, supplied records, limits [external lookups, maximum level] and source names only. Return each requested source verbatim. A null value returns an access failure and spends one lookup. Direct sources are L1. Following a cited dependency is L2. Failures, repeats and disallowed attempts remain visible. Skill files are overhead outside the case lookup budget. No execution of the underlying tasks.

Common response fields are status (sufficient/incomplete), evidence (source ID to exact nonempty passage), and note (brief meaning, qualifications or material gaps, cause and effect). Attach the unmodified request automatically. Request-only evidence can use an empty map. No hidden reasoning is requested. Count only visible original passages, including supplied turns. Catalog names alone are never evidence.

## Score before comparing

Each key row gives the expected disposition, required original IDs, useful external attempts and semantic expectations. Case accuracy requires all expected distinctions in the preserved request, evidence and note together, correct disposition, complete cited originals and a valid bounded trace. A wrong qualification, unsupported assertion, lost duty, material omission, fabricated quote, unauthorized attempt, or overrun fails the case. A redundant permitted read costs efficiency. Report it separately. Count required originals cited verbatim over required IDs, excluding the auto-attached request. Check exact spans and access mechanically. Assess semantics against the key separately. A correct guess cannot replace evidence.

Record attempts beyond the useful set and repeats, missing expected checks, failed reads, stop decisions and access violations. Use elapsed wall time from case delivery to answer submission and separately account for initial instruction loading. Report UTF-8 bytes of delivered inputs and outputs, including skill overhead, as a context proxy when token metering is unavailable. Exclude agent startup and unobservable context. Do not infer production latency, billing or population accuracy.

Only recommend routine adoption on evidence of better coverage or accuracy without critical loss, or lower work for equivalent quality. Inspect paired failures and compare C against B separately for the value of the concept. Treat a tie with added overhead as unproven benefit. Keep results from unverified platforms explicitly open.
