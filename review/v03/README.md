# EJJ Context Discovery v0.3

[Installable ZIP](../../dist/ejj-context-discovery-v0.3.zip) · [Instructions](../../.agents/skills/ejj-context-discovery/SKILL.md) · [Optional concept](../../.agents/skills/ejj-context-discovery/references/concept.md)

This standalone release makes remaining limits explicit across handoffs, separates blocked questions from reachable ones and follows test inputs through to assertions. A caller may supply existing evidence, failed checks and a remaining allowance. No caller or external service is required.

## Release checks

| Check | Observation |
| --- | --- |
| [Ten cases](checks.md) frozen before revision | Manual review located cases 1–4 in L0 and stopping, 5–6 in L1 and handoff, 7–8 in source choice and conflict handling, 9–10 in L1 and the execution boundary. |
| ZIP | The two packaged Markdown files matched the checked-in sources byte for byte. |
| Local Codex | The extracted package appeared enabled in repository scope. The [offline request probe](requests.jsonl) exposed the description in both requests. Only explicit invocation included the body. Neither loaded the concept. The probe ended before inference. |
| [Flask replay](replay.py) | The first search exposed four of six checkpoints. The second located the lowercase route registration and matching response assertion, bringing the total to six within two lookups. |

The [v0.2 trial](../v02/README.md) found that all three conditions missed the Flask response body under a two-lookup limit. The replay retains the first search from v0.1 in case 18 and substitutes a targeted second search using the same reader. The search was selected with the answer visible. This demonstrates reachability only. No new blinded model comparison, automatic activation study, live ChatGPT Work test or Intent Recovery integration was performed. The v0.2 measurements apply only to that trial.

## Reproduce offline

Run from the repository root using Python 3.12. The first command checks the package. Add `--build` to rebuild it from the two source files. The historical checks use their archived ZIPs.

```sh
python3 -B review/v03/package.py
python3 -B review/v01/verify.py
python3 -B review/v02/verify.py
```

For the optional replay, install ripgrep and place a clean [Flask checkout](https://github.com/pallets/flask/tree/ab8149664182b662453a563161aa89013c806dc9) in a directory named `repos/flask`. Pass its parent directory.

```sh
python3 -B review/v03/replay.py /path/to/repos
```
