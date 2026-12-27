# Contributing

Thanks for your interest in Dynamic API Client Generator.

## Setup

- Python 3.9 or newer
- pip install -r requirements.txt
- python -m unittest discover -s tests -v

## Process

- Open an issue first for review gate, prompt, or output safety changes.
- A missing package or key must be a clear setup error, never a mock class saved as success.
- Add tests for empty docs, broken generated code, empty replies, model errors, and overwrite protection.
- Never commit real API keys or private API documentation in fixtures. Use synthetic docs.
