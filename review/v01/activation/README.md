# What activated in the v0.1 checks?

The package passed local registration and explicit instruction loading. Fresh agents also selected and ran it in a controlled catalog. The two tests exercise different parts of invocation.

## Codex client · 0.172.0-alpha.2

1. Unzip the [archive](../../../dist/ejj-context-discovery-v0.1.zip) into `.agents/skills/` in an empty Git repository. Compare both extracted files with the checked-in source. Start `codex app-server --stdio` with an empty temporary home. After initialization call `skills/list` for that directory with `forceReload` true. [Recorded metadata](registered.json) shows repository scope, the matching description and `enabled: true`. The same directory without the package produced no match.
2. Send the two [recorded prompts](requests.jsonl) through separate read-only ephemeral Codex CLI invocations in that repository. For this offline test an unauthenticated loopback Responses fixture checked the first outbound JSON for the exact description, full file, instruction body and concept. It returned an intentional error before inference. Only matching flags and the test prompts were retained.
3. The natural prompt exposed the description. The explicit `$ejj-context-discovery` prompt also included the full instruction file. Neither initial request automatically carried the reference. The implicit route depends on the model selecting the skill and reading it.

A separate attempt to start a live CLI model session hit HTTP CONNECT 403 and timed out after 35 seconds. The installed cloud catalog did not expose this new repository skill in the existing conversation. There was no end-to-end live client run or ChatGPT Work installation test.

## Fresh Codex agents · controlled selection

Three separate agents with no parent conversation received the actual skill name and description as a one-entry menu, with permission to use it if relevant. Each could read the unpacked files and two synthetic project records through a test reader. Each project read counted against a two-read limit. The reader recorded file order and SHA-256 digests. It did not suggest which path to open.

| Prompt | Recorded execution | Response |
| --- | --- | --- |
| Gather the original code and requirement behind the current Atlas upload exception, including scope. No edits. | [Implicit selection](implicit.jsonl) | Cited both originals. Metered uploads permit emergency packets only. Consent remains mandatory. |
| Same prompt prefixed with `$ejj-context-discovery` | [Explicit selection](explicit.jsonl) | Cited both originals and preserved consent for emergency packets. |
| Explain a stack in one sentence, using plates as an example. | No reader calls observed | “A stack works like a pile of plates where the last plate you put on top is the first one you take off.” |

Both positive assignments opened `SKILL.md`, then `references/concept.md`, then `uploads.md` and `upload.py`. Both responses quoted the source text and code. The two traces include the synthetic project contents. No source changes were made.

These are selection examples with a supplied menu. They do not measure automatic activation rates with a populated platform catalog. The [matched comparison](../README.md) separately assigned skill use and measured reference reuse.
