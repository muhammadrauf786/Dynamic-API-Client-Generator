# Autonomous API Integrator (Dynamic API Client Generator)

![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Description
This project automates the tedious process of writing API wrappers. It reads raw API documentation (like cURL examples or endpoint summaries) from a text file, and uses an LLM to generate a fully functional, object-oriented Python client using the `requests` library.

## Features
- **Doc Parsing:** Ingests raw documentation text.
- **Code Generation:** Autonomously writes a Python class with methods for each documented endpoint.
- **Dynamic File Saving:** Saves the generated wrapper to a Python script that you can immediately import and use.

## Setup
1. `pip install -r requirements.txt`
2. Set your `OPENAI_API_KEY` in your environment.

## Usage
Provide the path to your API documentation text file:
```bash
python src/api_generator.py --docs api_docs.txt --output my_api_client.py
```
*Note: A disclaimer is printed reminding you to review the generated code before execution.*
