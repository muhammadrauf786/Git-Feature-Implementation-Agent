# Contributing

Thanks for your interest in Git Feature Implementation Agent.

## Setup

- Python 3.9 or newer, git with an identity configured
- pip install -r requirements.txt
- python -m unittest discover -s tests -v

## Process

- Open an issue first for folder handling, gating, or prompt changes.
- Never delete a folder the tool did not create. Guard with a marker and refuse otherwise.
- Failures must exit non zero before any branch or commit exists.
- Add tests with fake model replies: failures, empty content, broken code, missing key.
- Use synthetic feature requests only. Never commit API keys.
