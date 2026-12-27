# Dynamic API Client Generator: Docs to a Python Requests Wrapper

A small Python experiment that reads raw API documentation from a text file and asks a language model to draft an object oriented Python client class using requests, saved to a file with a review warning header.

Full write-up: https://muhammadrauf.com/dynamic-api-client-generator-python/

## Scope, read first

This is not an OpenAPI or Swagger generator. It does not parse a specification, compile the returned code, count endpoint coverage, or scan the draft for unsafe calls. Without the package or API key it writes a fixed mock class with no methods and exits with success, even for empty documentation. Model errors are written into the output file as a comment, also with a success exit. An existing output file is overwritten silently. Read every generated line before importing it.

## Features

- Reads raw API documentation from a text file, cURL examples or endpoint summaries
- Prompt asks for a requests based class, base URL and optional API key constructor, one method per endpoint
- Strips markdown fences from the model reply
- Writes the draft with a review warning header
- Bundled sample docs for a three endpoint todo API

## Installation

```bash
git clone https://github.com/muhammadrauf786/Dynamic-API-Client-Generator.git
cd Dynamic-API-Client-Generator
pip install -r requirements.txt
python src/api_generator.py --docs api_docs.txt --output my_api_client.py
```

Set OPENAI_API_KEY in your environment for a live generation. Python 3.9 or newer. Strip credential examples and private hostnames from documentation before running, the whole file is sent to the model API.

## Testing

```bash
python -m unittest discover -s tests -v
```

One import test exists and passed in the 2026-12-27 check. Probes that day found the fixed mock for the bundled and empty docs with success exits, clean failure for a missing docs file, tracebacks for directory input, invalid encoding, and unwritable output, silent overwrite of an existing file, broken syntax and empty replies accepted, and model errors returned as file content. Live generation quality was not verified because the package was unavailable in the check environment.

## Limitations

- No OpenAPI parsing, endpoint coverage check, or compile check on generated code
- Prompt does not require auth header scheme, timeouts, retries, pagination, or error types
- Reply capped at 800 tokens, larger APIs truncate mid class without warning
- Fixed mock class without package or key, success exit code, empty docs accepted
- Model errors and empty replies written as the client file, success exit code
- Existing output files overwritten silently, no force flag or backup
- Documentation sent to the model unchanged: injection and secret disclosure surface
- Unpinned dependencies, hardcoded older model, mixed old and new client setup, no timeout or retry

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Compile and coverage checks, honest failure exits, and overwrite protection are the highest value first fixes.

## License

MIT License. See the `LICENSE` file for details. Copyright holder Shahzad Sial as stated in that file.

Maintainer: Muhammad Rauf. Related AI automation work: https://muhammadrauf.com/ai-solutions/
