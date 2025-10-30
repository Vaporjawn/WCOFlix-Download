# Contributing to WCOFlix Downloader

🎉 Thanks for your interest in contributing! This project is now open source and we welcome all forms of help—from typo fixes to major feature proposals.

## Ways to Contribute

- **Report bugs** using [GitHub Issues](https://github.com/victorwilliams/WCOFlix-Download/issues) and include steps to reproduce.
- **Suggest enhancements** by opening a feature request issue before you start coding.
- **Improve documentation** in `README.md`, the developer guides, or inline comments.
- **Submit pull requests** for code improvements, refactors, or new features.

## Project Structure

The quick overview:

- `main.py` is the primary entry point for the CLI experience.
- `wcoflix/` contains the modular package—see `ARCHITECTURE.md` for deeper context.
- Supporting documentation (architecture, developer guide, quick start) lives at the repository root.

## Development Workflow

1. **Fork** the repository and create your branch from `main`.
2. **Set up** your environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   playwright install chromium
   ```
3. **Run the linter/tests** (add more as needed):
   ```bash
   python -m py_compile wcoflix/*.py
   python -c "from wcoflix import WCOFlixDownloader; print('✓ import works')"
   ```
4. **Add or update documentation** alongside code changes.
5. **Submit a pull request** that references the related issue and explains the change.

## Pull Request Checklist

- Keep PRs focused; prefer multiple smaller PRs over a single large one.
- Include screenshots or logs when changing UX or CLI behavior.
- Update relevant docs (`README.md`, `QUICKSTART.md`, etc.).
- Add or update tests where practical.
- Run `python -m py_compile wcoflix/*.py` before submitting.

## Coding Guidelines

- Follow Python 3.10+ syntax and best practices.
- Use type hints when adding new modules or signatures.
- Keep modules single-purpose—see `ARCHITECTURE.md` for module responsibilities.
- Add concise comments only when logic is non-obvious.

## Communication

- For security issues, please email the maintainers rather than opening a public issue.
- For general questions, open a discussion thread or use issue templates.

## Legal & Ethical Use

This downloader is provided under the MIT License. Please respect the terms of service of any site you interact with and ensure your usage complies with local laws.

Thanks for helping make WCOFlix Downloader better for everyone! 🙌
