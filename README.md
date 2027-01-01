# AI QA Test Case Generator

An open-source starter project that uses the Anthropic Claude API to turn software requirements and user stories into structured QA test cases.

## Why this project?

Writing test cases from requirements is repetitive and can lead to missed negative, boundary, and validation scenarios. This tool provides a practical starting point for QA engineers and small development teams by helping them:

- Generate positive and negative test scenarios.
- Identify boundary and input-validation cases.
- Organize test cases with IDs, steps, expected results, priorities, and types.
- Highlight assumptions and gaps in unclear requirements.
- Export generated test suites as Markdown.

The output is an assistant for QA work, not a replacement for human review. Testers should validate generated cases against actual product requirements.

## Features

- Simple Streamlit web interface.
- Claude-powered test case generation.
- Web, mobile, API, and desktop application contexts.
- Standard, detailed, and comprehensive coverage options.
- Markdown export.
- API key entered at runtime; no key is stored in the repository.

## Requirements

- Python 3.10+
- An Anthropic API key with access to a supported Claude model.

## Run locally

1. Clone the repository:

   ```bash
   git clone https://github.com/YOUR-USERNAME/ai-qa-test-case-generator.git
   cd ai-qa-test-case-generator
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   ```

   Windows PowerShell:

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

   macOS/Linux:

   ```bash
   source .venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the app:

   ```bash
   streamlit run app.py
   ```

5. Paste your Anthropic API key into the sidebar field and enter a requirement.

Alternatively, set `ANTHROPIC_API_KEY` as an environment variable before launching the app.

## Example input

> As a registered user, I want to reset my password using my email address so that I can regain access if I forget my password.

The app asks Claude to produce positive, negative, boundary, validation, and relevant security scenarios, plus assumptions and requirement gaps.

## Security notes

- Never commit API keys, passwords, or other secrets.
- The `.gitignore` file excludes common local secret and environment files.
- The API key is entered at runtime and is not intentionally written to disk by this app.
- Review Anthropic's current API terms and pricing before use.

## Roadmap

- [ ] Export to CSV and Excel.
- [ ] Add test case generation from uploaded requirement documents.
- [ ] Add test case quality checks and duplicate detection.
- [ ] Add Playwright test skeleton generation.
- [ ] Add optional test management integrations.

## Project status

This is an early-stage proof of concept intended for learning, experimentation, and community feedback. Contributions, bug reports, and suggestions are welcome.

## License

MIT License. See [LICENSE](LICENSE).
