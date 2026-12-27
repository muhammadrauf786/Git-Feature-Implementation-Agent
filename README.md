# Git Feature Implementation Agent: AI Git PR Creator Simulation in Python

A small Python experiment that simulates an AI developer workflow. Given a feature request, it creates an isolated local git repository, makes a feature branch, generates one Python script with a model, commits it, and prints a pull request description draft.

Full write-up: https://muhammadrauf.com/ai-git-pr-creator-agent-python/

## Scope and safety, read first

This is a local simulation. It opens no pull request, pushes nowhere, and reads no diff. Warning: every run recursively deletes an existing folder named mock_repo in the current directory without checking ownership, so only run it somewhere disposable. When the package or API key is missing, or a call fails, a mock script or error comment is committed on the feature branch and the workflow reports complete with exit zero. Empty feature requests are accepted. Generated code is never compiled, run, or tested, and is capped at 500 tokens. Live model behaviour was not verified in the 2026-12-27 check because the package was unavailable.

## Features

- Isolated dummy git repository with initial commit and feature branch
- Model generated standalone Python script from a feature request
- Automatic staging and commit with the feature in the commit message
- Model generated pull request description draft with title, summary, and testing steps
- Command line interface with a required feature flag

## Installation

```bash
git clone https://github.com/muhammadrauf786/Git-Feature-Implementation-Agent.git
cd Git-Feature-Implementation-Agent
pip install -r requirements.txt
python src/pr_agent.py --feature "Create a Python script that generates a random password of length 16"
```

Set OPENAI_API_KEY in your environment for a live run. Python 3.9 or newer, git on your path with an identity configured.

## Testing

```bash
python -m unittest discover -s tests -v
```

One test exists and passed in the 2026-12-27 check. Probes that day found a mock file committed with exit zero when the package was absent, an empty feature accepted and committed, a missing feature flag rejected with exit two, a planted file inside mock_repo deleted by the next run, and with a fake model an error comment returned as code, broken code passed through unchecked, and the description function attempting a live call without a key check.

## Limitations

- Deletes a fixed folder recursively without ownership check or confirmation
- Simulation only: no remote, no push, no real pull request, no diff read
- Mocks and errors committed as features, workflow complete with exit zero
- No syntax check, execution, or tests for generated code, 500 token cap truncates silently
- Fixed branch and filename, one standalone script per run, no existing code read
- Hardcoded dated model, unpinned dependency, no timeout, retry, or temperature setting
- One import test only, no fake reply tests

## Contributing

See CONTRIBUTING.md. Folder handling, failure behaviour, and code gating changes need fake model reply tests first.

## License

MIT License. See the `LICENSE` file for details. Copyright holder Shahzad Sial as stated in that file.

Maintainer: Muhammad Rauf. Related AI automation work: https://muhammadrauf.com/ai-solutions/
