# Contributing to ScopeProof

Thanks for helping. ScopeProof is a small, deterministic CLI, and contributions that keep it that
way are the easiest to merge.

## Ground rules

- No LLM calls and no network or cloud services: every check must be deterministic and offline.
- Keep new dependencies to a minimum and explain why one is needed.
- Prefer extending an existing check or module over adding a new layer.
- Keep CLI output stable; if you change it, update the tests.

## Development setup

```bash
git clone https://github.com/SomeTimeDev/scopeproof.git
cd scopeproof
pip install -e ".[dev]"
```

## Before opening a pull request

```bash
python -m pytest -q
python -m ruff check .
```

## Good places to start

- A new drift check, or a better heuristic for an existing one, in `scopeproof/checks/`.
- Hook or CI examples for coding agents other than Claude Code.
- Indexing for languages other than Python (see the roadmap in the README).
- Clearer suggestions in the reports.

Open an issue first for larger changes so we can agree on the scope.

## Reporting bugs

Use the bug report template and include the command you ran, your `scopeproof.yml` and
`.scopeproof/task.yml` (or a minimal version), and the report output.

By contributing, you agree that your contributions are licensed under the MIT License.
